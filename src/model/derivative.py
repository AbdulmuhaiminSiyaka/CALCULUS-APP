# src/model/derivative.py

from sympy import diff, Symbol
from src.model.base_calculator import BaseCalculator

class DerivativeCalculator(BaseCalculator):
    """
    Calculates the derivative of a given expression with respect to a variable.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the DerivativeCalculator.
        Args:
            expression_str (str): The expression to differentiate.
            variable_str (str): The variable with respect to which to differentiate.
        """
        super().__init__(expression_str, variable_str)
        if self.variable is None:
            raise ValueError("Variable cannot be empty for derivative calculation.")

    def calculate(self):
        """
        Performs the differentiation.
        Returns:
            sympy.Expr: The result of the differentiation.
        """
        # Perform the symbolic differentiation
        self.result = diff(self.expression, self.variable)
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for differentiation.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given expression: ${self.expression}$",
            f"Variable of differentiation: ${self.variable}$",
            f"Applying the differentiation rule with respect to ${self.variable}$...",
            f"The derivative is: ${self.result}$"
        ]
        return steps

