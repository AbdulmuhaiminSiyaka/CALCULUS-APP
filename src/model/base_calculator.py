# src/model/base_calculator.py

from sympy import sympify, Symbol

class BaseCalculator:
    """
    Base class for all mathematical calculators.
    Provides common initialization for expression and variable,
    and a placeholder for step generation.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the base calculator with a mathematical expression and variable.
        Args:
            expression_str (str): The string representation of the mathematical expression.
            variable_str (str): The string representation of the variable.
        """
        try:
            # Attempt to parse the expression string into a SymPy expression
            self.expression = sympify(expression_str)
            # Create a SymPy Symbol for the variable. If variable_str is empty,
            # a default symbol might be used by specific calculator implementations.
            self.variable = Symbol(variable_str) if variable_str else None
        except Exception as e:
            raise ValueError(f"Invalid expression or variable input: {e}")

    def calculate(self):
        """
        Abstract method to be implemented by subclasses for performing the calculation.
        """
        raise NotImplementedError("Subclasses must implement the 'calculate' method.")

    def get_steps(self):
        """
        Abstract method to be implemented by subclasses for generating step-by-step explanations.
        Returns:
            list: A list of strings, each representing a step in the calculation.
        """
        return ["No detailed steps available for this operation yet."]

