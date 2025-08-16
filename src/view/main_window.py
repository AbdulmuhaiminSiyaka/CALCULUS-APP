# src/view/main_window.py

from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QTextBrowser, QListWidget, QDialog, QSizePolicy, QScrollArea
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import Qt, QUrl, QSize

# Import the generated UI class (from ui_interface.py)
# Make sure ui_interface.py is in the same directory or accessible via sys.path
from src.view.ui_interface import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Calculus Calculator")
        # Add Recent Calculations button directly to the top of the main layout
        self.history_button = QPushButton("RECENT CALCULATIONS")
        self.history_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                padding: 8px 24px;
                border-radius: 16px;
                font-size: 16px;
                font-weight: bold;
                border: none;
                margin: 4px 0;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #b01708;
            }
        """)
        # Insert at the top of the main layout
        main_layout = self.centralWidget().layout() if self.centralWidget() else None
        if main_layout:
            main_layout.insertWidget(0, self.history_button)
        else:
            # fallback: set a new layout if none exists
            central = self.centralWidget() or QWidget(self)
            layout = QVBoxLayout(central)
            layout.addWidget(self.history_button)
            self.setCentralWidget(central)
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Calculus Calculator")
        # Create and add a visible Recent Calculations button to the right panel
        self.history_button = QPushButton("RECENT CALCULATIONS")
        self.history_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                padding: 12px 32px;
                border-radius: 24px;
                font-size: 18px;
                font-weight: bold;
                border: none;
                margin: 10px 0;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #b01708;
            }
        """)
        right_layout = self.ui.frame_3.layout()
        if not right_layout:
            right_layout = QtWidgets.QVBoxLayout(self.ui.frame_3)
            self.ui.frame_3.setLayout(right_layout)
        right_layout.addWidget(self.history_button)
    """
    The main window (View) of the calculus calculator application.
    Loads UI from ui_interface.py and integrates dynamic input/output elements.
    """
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setWindowTitle("Calculus Calculator")
        self.calculate_button = QPushButton("Calculate")
        self.calculate_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                padding: 12px 32px;
                border-radius: 24px;
                font-size: 18px;
                font-weight: bold;
                border: none;
                margin: 10px 0;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #367c39;
            }
        """)
        self.instructions_button = QPushButton("How to Use")
        self.instructions_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                padding: 12px 32px;
                border-radius: 24px;
                font-size: 18px;
                font-weight: bold;
                border: none;
                margin: 10px 0;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #b01708;
            }
        """)
        # ...existing code...
        self._integrate_calculator_elements()
        self._connect_signals()
    # Removed duplicate __init__ method

    def _integrate_calculator_elements(self):
        """
        Integrates the expression input, variable input, operation selector,
        limit inputs, calculate button, output display, and steps display
        into the existing layout structure defined by ui_interface.py.
        """
        # The ui_interface.py already sets up main_layout, left_layout (for self.ui.frame),
        # and right_layout (for self.ui.frame_3).

        # We need to add our calculator-specific widgets to one of these layouts.
        # Let's add them to the left_layout, which is currently inside self.ui.frame.

        # Access the left_layout from the generated UI
        # ui_interface.py sets self.frame.setLayout(left_layout)
        # So, we can get the layout directly from the frame.
        left_layout = self.ui.frame.layout()
        if not left_layout: # Fallback if layout wasn't set (shouldn't happen if ui_interface.py is correct)
            left_layout = QtWidgets.QVBoxLayout(self.ui.frame)
            self.ui.frame.setLayout(left_layout)
        
        # Clear existing widgets from left_layout if they conflict with new inputs
        # (e.g., the original labels and icon in frame)
        # We'll re-add the "RECENT CALCULATIONS" button at the end.
        while left_layout.count():
            item = left_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater() # Delete the widget to free memory

        # --- Add Input Widgets ---
        self.operation_label = QLabel("Select Operation:")
        self.operation_selector = QComboBox()
        self.operation_selector.addItems([
            "Derivative", "Integral", "Limit",
            "Laplace Transform", "Inverse Laplace Transform",
            "Fourier Transform", "Inverse Fourier Transform"
        ])
        
        self.expression_label = QLabel("Expression (e.g., sin(x**2) + 2*x):")
        self.expression_input = QLineEdit()
        self.expression_input.setPlaceholderText("Enter mathematical expression")

        self.variable_label = QLabel("Variable (e.g., x, t, s):")
        self.variable_input = QLineEdit()
        self.variable_input.setPlaceholderText("Enter variable of differentiation/integration/transform")

        # Limit Specific Inputs (initially hidden)
        self.limit_point_label = QLabel("Limit Point (e.g., 0, oo for infinity):")
        self.limit_point_input = QLineEdit()
        self.limit_point_input.setPlaceholderText("Enter point for limit evaluation")
        self.limit_direction_label = QLabel("Limit Direction:")
        self.limit_direction_selector = QComboBox()
        self.limit_direction_selector.addItems(["Both", "+", "-"])
        
        # --- Add Buttons (Styled like reference image) ---
        button_style = """
            QPushButton {
                background-color: #f5f5f5;
                color: #222;
                padding: 12px 32px;
                border-radius: 24px;
                font-size: 18px;
                font-weight: bold;
                border: none;
                margin: 10px 0;
                letter-spacing: 2px;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
            }
            QPushButton:pressed {
                background-color: #cccccc;
            }
        """

        self.diff_button = QPushButton("🧮 DIFFERENTIATION")
        self.diff_button.setStyleSheet(button_style)
        self.int_button = QPushButton("∫ INTEGRATION")
        self.int_button.setStyleSheet(button_style)
        self.laplace_button = QPushButton("𝓛 LAPLACE TRANSFORM")
        self.laplace_button.setStyleSheet(button_style)
        self.fourier_button = QPushButton("𝓕 FOURIER TRANSFORM")
        self.fourier_button.setStyleSheet(button_style)
        self.instructions_button = QPushButton("❓ HOW TO USE")
        self.instructions_button.setStyleSheet(button_style)
        # Use the button from the UI file for Recent Calculations
        self.history_button = self.ui.pushButton_6

        # --- Add Buttons to the Right Layout (like reference image) ---
        right_layout = self.ui.frame_3.layout()
        if not right_layout:
            right_layout = QtWidgets.QVBoxLayout(self.ui.frame_3)
            self.ui.frame_3.setLayout(right_layout)
        right_layout.addWidget(self.diff_button)
        right_layout.addWidget(self.int_button)
        right_layout.addWidget(self.laplace_button)
        right_layout.addWidget(self.fourier_button)
        right_layout.addWidget(self.instructions_button)
        right_layout.addWidget(self.history_button)
        right_layout.addStretch()

        # Hide the original buttons in frame_3 as they are replaced
        self.ui.pushButton.hide()
        self.ui.pushButton_2.hide()
        self.ui.pushButton_3.hide()
        self.ui.pushButton_4.hide()
        self.ui.pushButton_5.hide()

        # --- Add Output Widgets ---
        self.output_label = QLabel("Result:")
        self.output_display = QWebEngineView()
        self.output_display.setHtml("<html><body><p>Results will appear here.</p></body></html>")
        self.output_display.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        self.steps_label = QLabel("Steps:")
        self.steps_display = QTextBrowser()
        self.steps_display.setPlaceholderText("Step-by-step explanations will appear here.")
        self.steps_display.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # --- Add Widgets to the Left Layout (self.ui.frame) ---
        # This will stack them vertically in the left panel.
        left_layout.addWidget(self.operation_label)
        left_layout.addWidget(self.operation_selector)
        left_layout.addWidget(self.expression_label)
        left_layout.addWidget(self.expression_input)
        left_layout.addWidget(self.variable_label)
        left_layout.addWidget(self.variable_input)
        left_layout.addWidget(self.limit_point_label)
        left_layout.addWidget(self.limit_point_input)
        left_layout.addWidget(self.limit_direction_label)
        left_layout.addWidget(self.limit_direction_selector)
        left_layout.addWidget(self.calculate_button)
        left_layout.addWidget(self.instructions_button)
        left_layout.addStretch() # Push widgets to the top

        # --- Add Output Widgets to the Right Layout (self.ui.frame_3) ---
        # Access the right_layout from the generated UI
        right_layout = self.ui.frame_3.layout()
        if not right_layout: # Fallback
            right_layout = QtWidgets.QVBoxLayout(self.ui.frame_3)
            self.ui.frame_3.setLayout(right_layout)

        # Clear existing widgets from right_layout if they conflict
        while right_layout.count():
            item = right_layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

        right_layout.addWidget(self.output_label)
        right_layout.addWidget(self.output_display)
        right_layout.addWidget(self.steps_label)
        right_layout.addWidget(self.steps_display)
        right_layout.addStretch() # Push widgets to the top

        # Hide the original buttons in frame_3 as they are replaced by the QComboBox
        self.ui.pushButton.hide()
        self.ui.pushButton_2.hide()
        self.ui.pushButton_3.hide()
        self.ui.pushButton_4.hide()
        self.ui.pushButton_5.hide() # CONTACT US button

        # Hide other decorative elements from the .ui file if they are no longer needed
        # and conflict with the new layout.
        self.ui.widget_4.hide()
        self.ui.frame_4.hide()
        self.ui.label.hide()
        self.ui.frame_5.hide()
        self.ui.label_2.hide()
        self.ui.frame_6.hide()
        self.ui.frame_7.hide()
        self.ui.label_3.hide()
        self.ui.frame_8.hide()
        self.ui.label_4.hide()
        
        # Ensure visibility of frames that now hold content
        self.ui.frame.show()
        self.ui.frame_3.show()


    def _connect_signals(self):
        """Connects all necessary UI signals to controller slots."""
        # Connect Calculate button to controller (if controller sets it)
        # Connect How to Use button to instructions dialog
        self.operation_selector.currentIndexChanged.connect(self._update_input_visibility)
        self._update_input_visibility(self.operation_selector.currentIndex()) # Initial call
        # Ensure history button is connected to controller (for dialog)

    def _perform_calculation(self):
        # TODO: Implement calculation logic
        pass

    def _update_input_visibility(self, index):
        """
        Slot to update the visibility of input fields based on the selected operation.
        """
        selected_operation = self.operation_selector.itemText(index)

        is_limit_selected = (selected_operation == "Limit")

        self.limit_point_label.setVisible(is_limit_selected)
        self.limit_point_input.setVisible(is_limit_selected)
        self.limit_direction_label.setVisible(is_limit_selected)
        self.limit_direction_selector.setVisible(is_limit_selected)

        self.variable_input.setVisible(True)
        self.variable_label.setVisible(True)

    def update_output(self, result_latex, steps=None, is_error=False):
        """
        Updates the output display with the calculation result and steps.
        Args:
            result_latex (str): The LaTeX string of the result.
            steps (list): A list of strings representing the calculation steps.
            is_error (bool): True if the message is an error, False otherwise.
        """
        if is_error:
            self.output_display.setHtml(f"<html><body><p style='color:red;'>{result_latex}</p></body></html>")
            self.steps_display.clear()
        else:
            html_content = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <title>Result</title>
                <script type="text/x-mathjax-config">
                    MathJax.Hub.Config({{
                        tex2jax: {{inlineMath: [['$','$'], ['\\(','\\)']]}},
                        "HTML-CSS": {{ availableFonts: ["TeX"] }}
                    }});
                </script>
                <script type="text/javascript"
                    src="https://cdnjs.cloudflare.com/ajax/libs/mathjax/2.7.7/MathJax.js?config=TeX-MML-AM_CHTML">
                </script>
                <style>
                    body {{ font-family: Arial, sans-serif; margin: 10px; }}
                    .math-output {{ font-size: 1.2em; }}
                </style>
            </head>
            <body>
                <div class="math-output">{result_latex}</div>
            </body>
            </html>
            """
            self.output_display.setHtml(html_content)

            if steps:
                self.steps_display.clear()
                for i, step in enumerate(steps):
                    # Removed dollar signs from steps display for readability
                    self.steps_display.append(f"<b>Step {i+1}:</b> {step.replace('$', '').replace('$$', '')}")
            else:
                self.steps_display.clear()
                self.steps_display.setPlaceholderText("No detailed steps available for this calculation.")
    
    # Removed dialog-based history. Use sidebar instead.
    def show_history_dialog(self, history_data, load_callback):
        print("DEBUG: show_history_dialog called in MainWindow")
        """
        Displays a dialog showing recent calculations.
        Args:
            history_data (list): A list of dictionaries, each representing a past calculation.
            load_callback (function): A function to call when a history item is selected for loading.
        """
        history_dialog = QDialog(self)
        history_dialog.setWindowTitle("Recent Calculations")
        history_dialog.resize(600, 400)

        layout = QVBoxLayout()
        history_dialog.setLayout(layout)

        history_list_widget = QListWidget()
        history_list_widget.setSelectionMode(QListWidget.SingleSelection)

        if history_data and len(history_data) > 0:
            for item in history_data:
                display_text = f"{item.get('operation', 'N/A')}: {item.get('expression', 'N/A')} -> {item.get('result_preview', 'N/A')}"
                history_list_widget.addItem(display_text)
        else:
            history_list_widget.addItem("No recent calculations yet.")

        layout.addWidget(history_list_widget)

        load_button = QPushButton("Load Selected Calculation")
        load_button.clicked.connect(lambda: self._load_selected_history_item(history_list_widget, history_data, load_callback, history_dialog))
        layout.addWidget(load_button)

        history_dialog.exec_()

    def _load_selected_history_item(self, list_widget, history_data, load_callback, dialog):
        selected_items = list_widget.selectedItems()
        if selected_items:
            index = list_widget.row(selected_items[0])
            if 0 <= index < len(history_data):
                load_callback(history_data[index])
                dialog.accept()
            else:
                self.update_output("Error: Invalid history item selected.", is_error=True)
        else:
            self.update_output("Please select a calculation to load.", is_error=True)

    def load_calculation_into_inputs(self, calc_data):
        """
        Loads a selected calculation's details back into the input fields.
        This method is called by the controller.
        """
        self.expression_input.setText(calc_data.get('expression', ''))
        self.variable_input.setText(calc_data.get('variable', ''))
        
        operation_text = calc_data.get('operation', '')
        index = self.operation_selector.findText(operation_text)
        if index != -1:
            self.operation_selector.setCurrentIndex(index)
        
        if operation_text == "Limit":
            self.limit_point_input.setText(calc_data.get('limit_point', ''))
            limit_direction_text = calc_data.get('limit_direction', 'Both')
            direction_index = self.limit_direction_selector.findText(limit_direction_text)
            if direction_index != -1:
                self.limit_direction_selector.setCurrentIndex(direction_index)
        
        self.update_output(calc_data.get('result_latex', ''), calc_data.get('steps', []))

    def _show_instructions_dialog(self):
        """
        Displays a dialog with instructions on how to use the calculator.
        """
        instructions_dialog = QDialog(self)
        instructions_dialog.setWindowTitle("How to Use the Calculus Calculator")
        instructions_dialog.setGeometry(250, 250, 700, 500)
        
        layout = QVBoxLayout(instructions_dialog)
        
        instructions_text = QTextBrowser()
        instructions_text.setReadOnly(True)
        
        # HTML content for instructions (dollar signs removed for readability)
        instructions_html = """
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body { font-family: Arial, sans-serif; margin: 15px; line-height: 1.6; }
                h2 { color: #333; }
                h3 { color: #555; margin-top: 20px; }
                ul { list-style-type: disc; margin-left: 20px; }
                li { margin-bottom: 5px; }
                b { color: #000; }
                code { background-color: #eee; padding: 2px 4px; border-radius: 3px; font-family: monospace; }
            </style>
        </head>
        <body>
            <h2>Welcome to the Calculus Calculator!</h2>
            <p>This tool helps you evaluate various calculus operations and provides step-by-step explanations.</p>

            <h3>1. Basic Usage</h3>
            <ul>
                <li><b>Select Operation:</b> Choose the desired calculus operation (Derivative, Integral, Limit, Laplace, Fourier, Inverse Laplace, Inverse Fourier) from the dropdown menu.</li>
                <li><b>Expression:</b> Enter your mathematical expression in this field. Use standard Python/SymPy syntax (e.g., <code>x**2</code> for x^2, <code>sin(x)</code> for sin(x), <code>exp(x)</code> for e^x, <code>log(x)</code> for ln(x), <code>sqrt(x)</code> for sqrt(x)).</li>
                <li><b>Variable:</b> Enter the variable with respect to which the operation will be performed (e.g., <code>x</code>, <code>t</code>, <code>s</code>, <code>omega</code>, <code>f</code>).</li>
                <li><b>Calculate Button:</b> Click this button to perform the calculation.</li>
            </ul>

            <h3>2. Specific Operation Inputs</h3>
            <ul>
                <li><b>Limit:</b>
                    <ul>
                        <li><b>Limit Point:</b> Enter the value the variable approaches (e.g., <code>0</code>, <code>oo</code> for infinity, <code>-oo</code> for negative infinity).</li>
                        <li><b>Limit Direction:</b> Choose the direction of approach (<code>Both</code>, <code>+</code> for from the right, <code>-</code> for from the left).</li>
                    </ul>
                </li>
                <li><b>Fourier/Inverse Fourier Transforms:</b>
                    <ul>
                        <li>For Fourier Transform, the variable is typically <code>t</code> (time).</li>
                        <li>For Inverse Fourier Transform, the variable is typically <code>omega</code> (angular frequency) or <code>f</code> (ordinary frequency). The calculator will internally handle conversion if you provide <code>f</code>.</li>
                    </ul>
                </li>
            </ul>

            <h3>3. Understanding the Output</h3>
            <ul>
                <li><b>Result:</b> The calculated result will be displayed here in beautiful LaTeX format.</li>
                <li><b>Steps:</b> A detailed, step-by-step explanation of how the calculation was performed will appear below the result.</li>
            </ul>

            <h3>4. Recent Calculations</h3>
            <ul>
                <li><b>View Recent Calculations Button:</b> Click this button to open a dialog showing your past calculations.</li>
                <li>You can select a calculation from the list and click "Load Selected Calculation" to populate the main input fields with that history item, allowing you to re-run or modify it.</li>
            </ul>

            <h3>Tips for Expressions:</h3>
            <ul>
                <li><b>Exponents:</b> Use <code>**</code> for powers. For example, <code>x**2</code> for x^2, <code>(x+y)**3</code> for (x+y)^3.</li>
                <li><b>Multiplication:</b> Always use <code>*</code> for multiplication. For example, <code>2*x</code> for 2x, <code>x*y</code> for xy.</li>
                <li><b>Square Root:</b> Use <code>sqrt()</code>. For example, <code>sqrt(x)</code> for sqrt(x), <code>sqrt(x**2 + 1)</code> for sqrt(x^2+1).</li>
                <li><b>Absolute Value:</b> Use <code>Abs()</code>. For example, <code>Abs(x)</code> for |x|, <code>Abs(sin(x))</code> for |sin(x)|.</li>
                <li><b>Common Functions:</b>
                    <ul>
                        <li>Trigonometric: <code>sin()</code>, <code>cos()</code>, <code>tan()</code>.</li>
                        <li>Inverse Trigonometric: <code>asin()</code>, <code>acos()</code>, <code>atan()</code>.</li>
                        <li>Hyperbolic: <code>sinh()</code>, <code>cosh()</code>, <code>tanh()</code>.</li>
                        <li>Exponential: <code>exp()</code> for e^x.</li>
                        <li>Natural Logarithm: <code>log()</code> for ln(x).</li>
                    </ul>
                </li>
                <li><b>Constants:</b>
                    <ul>
                        <li><code>pi</code> for pi.</li>
                        <li><code>I</code> for the imaginary unit i (used in complex numbers).</li>
                        <li><code>oo</code> for positive infinity (infinity).</li>
                        <li><code>-oo</code> for negative infinity (negative infinity).</li>
                    </ul>
                </li>
                <li><b>Fractions:</b> Use <code>/</code> for division. Ensure proper parentheses for complex denominators, e.g., <code>1/(x+1)</code> for 1/(x+1).</li>
            </ul>
        </body>
        </html>
        """
        instructions_text.setHtml(instructions_html)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(instructions_text)
        
        layout.addWidget(scroll_area)
        
        close_button = QPushButton("Close")
        close_button.clicked.connect(instructions_dialog.accept)
        layout.addWidget(close_button)
        
        instructions_dialog.exec_()
