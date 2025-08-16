# src/controller/main_controller.py

from src.model.derivative import DerivativeCalculator
from src.model.integral import IntegralCalculator
from src.model.fourier import FourierTransform, InverseFourierTransform
from src.model.laplace import LaplaceTransform, InverseLaplaceTransform
from src.model.limit import Limit
from src.utils.history_manager import HistoryManager

from sympy import latex, sympify, Symbol, S

class MainController:
    """
    Controls the interaction between the View (MainWindow) and the Model (Calculator classes).
    Handles user input, performs calculations, updates the view, and manages history.
    """
    def __init__(self, view):
        """
        Initializes the MainController.
        Args:
            view: The MainWindow instance.
        """
        self.view = view
        self.history_manager = HistoryManager("calculation_history.json")
        self._connect_signals()

    def _connect_signals(self):
        """Connects all necessary UI signals to controller slots."""
        # Connect the calculate button to the calculation method (uses selected operation)
        self.view.calculate_button.clicked.connect(lambda: self._perform_calculation())
        # Connect the how to use button to the instructions dialog
        self.view.instructions_button.clicked.connect(self.view._show_instructions_dialog)
        # Connect the history button to show history dialog
        self.view.history_button.clicked.connect(self._show_history)

    def _perform_calculation(self, operation=None):
        """
        Performs the calculation based on the selected operation and updates the view.
        Also adds the calculation to the history.
        """
        expression_str = self.view.expression_input.text().strip()
        variable_str = self.view.variable_input.text().strip()
        # If operation is provided by button, set it in the selector
        if operation:
            index = self.view.operation_selector.findText(operation)
            if index != -1:
                self.view.operation_selector.setCurrentIndex(index)
        selected_operation = self.view.operation_selector.currentText()

        # Input validation
        if not expression_str:
            self.view.update_output("Please enter an expression.", is_error=True)
            self.view.steps_display.clear()
            return
        
        # Operations that explicitly require a variable input from the user
        operations_requiring_explicit_variable = ["Derivative", "Integral", "Limit"]
        
        if selected_operation in operations_requiring_explicit_variable and not variable_str:
            self.view.update_output("Please enter a variable for this operation.", is_error=True)
            self.view.steps_display.clear()
            return
        
        result_latex = ""
        steps = []
        # Initialize result to None to prevent UnboundLocalError
        result = None 
        
        calculation_data = {
            "operation": selected_operation,
            "expression": expression_str,
            "variable": variable_str,
            "limit_point": "", # Default for non-limit operations
            "limit_direction": "", # Default for non-limit operations
            "result_latex": "",
            "result_preview": "", # A simpler string for history list display
            "steps": []
        }

        try:
            if selected_operation == "Derivative":
                calculator = DerivativeCalculator(expression_str, variable_str)
                result = calculator.calculate()
                result_latex = rf"$$\frac{{d}}{{d{latex(calculator.variable)}}}\left({latex(calculator.expression)}\right) = {latex(result)}$$"
                steps = calculator.get_steps()

            elif selected_operation == "Integral":
                calculator = IntegralCalculator(expression_str, variable_str)
                result = calculator.calculate()
                result_latex = rf"$$\int {latex(calculator.expression)} d{latex(calculator.variable)} = {latex(result)} + C$$"
                steps = calculator.get_steps()

            elif selected_operation == "Limit":
                limit_point_str = self.view.limit_point_input.text().strip()
                limit_direction_str = self.view.limit_direction_selector.currentText()
                
                if not limit_point_str:
                    self.view.update_output("Please enter a limit point.", is_error=True)
                    return
                
                calculator = Limit(expression_str, variable_str, limit_point_str, limit_direction_str)
                result = calculator.calculate()
                
                # Construct LaTeX for the limit based on input details
                limit_operator_latex = rf"\lim_{{{latex(calculator.variable)} \to {latex(calculator.point)}}}"
                if calculator.direction == '+':
                    limit_operator_latex = rf"\lim_{{{latex(calculator.variable)} \to {latex(calculator.point)}^{{+}}}}"
                elif calculator.direction == '-':
                    limit_operator_latex = rf"\lim_{{{latex(calculator.variable)} \to {latex(calculator.point)}^{{-}}}}"

                result_latex = rf"$${limit_operator_latex} \left({latex(calculator.expression)}\right) = {latex(result)}$$"
                steps = calculator.get_steps()
                
                # Update calculation data for history
                calculation_data["limit_point"] = limit_point_str
                calculation_data["limit_direction"] = limit_direction_str

            elif selected_operation == "Laplace Transform":
                calculator = LaplaceTransform(expression_str, variable_str)
                result = calculator.calculate()
                # MODIFIED: Only output the result of the transform in LaTeX
                result_latex = rf"$${latex(result)}$$"
                steps = calculator.get_steps()

            elif selected_operation == "Inverse Laplace Transform":
                calculator = InverseLaplaceTransform(expression_str, variable_str)
                result = calculator.calculate()
                # MODIFIED: Only output the result of the inverse transform in LaTeX
                result_latex = rf"$${latex(result)}$$"
                steps = calculator.get_steps()

            elif selected_operation == "Fourier Transform":
                calculator = FourierTransform(expression_str, variable_str)
                results = calculator.calculate() # This returns a dictionary
                
                angular_latex = rf"$$F(\omega) = {latex(results['angular_expr'])} \quad \text{{(Angular Frequency)}}$$"
                ordinary_latex = rf"$$F(f) = {latex(results['ordinary_expr'])} \quad \text{{(Ordinary Frequency)}}$$"
                
                result_latex = "<br>".join([angular_latex, ordinary_latex])
                steps = calculator.get_steps()

            elif selected_operation == "Inverse Fourier Transform":
                calculator = InverseFourierTransform(expression_str, variable_str)
                result = calculator.calculate()
                result_latex = rf"$$f({latex(calculator.transform_variable)}) = {latex(result)}$$"
                steps = calculator.get_steps()

            else:
                self.view.update_output("Unknown operation selected.", is_error=True)
                return

            self.view.update_output(result_latex, steps)
            
            # Populate calculation data for history
            calculation_data["result_latex"] = result_latex
            # Create a simplified preview for the history list
            # Only attempt to convert result to string if it's not None
            calculation_data["result_preview"] = str(result)[:50] + ("..." if result is not None and len(str(result)) > 50 else "")
            calculation_data["steps"] = steps # Store steps for re-display
            self.history_manager.add_calculation(calculation_data)

        except ValueError as ve:
            self.view.update_output(f"Input Error: {ve}", is_error=True)
            self.view.steps_display.clear()
        except Exception as e:
            self.view.update_output(f"An unexpected error occurred: {e}", is_error=True)
            self.view.steps_display.clear()

    def _show_history(self):
        """
        Retrieves recent calculations and displays them in a dialog.
        """
        print("DEBUG: Recent Calculations button clicked. Fetching history...")
        history_data = self.history_manager.get_history()
        print(f"DEBUG: History data loaded: {history_data}")
        self.view.show_history_dialog(history_data, self._load_calculation_from_history)

    def _load_calculation_from_history(self, calc_data):
        """
        Callback method to load a selected calculation from history into the main inputs.
        This is called by the view's history dialog.
        """
        self.view.load_calculation_into_inputs(calc_data)
