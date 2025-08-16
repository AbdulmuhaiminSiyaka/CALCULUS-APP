# src/model/integral.py

from sympy import integrate, Symbol
from src.model.base_calculator import BaseCalculator

class IntegralCalculator(BaseCalculator):
    """
    Calculates the indefinite integral of a given expression with respect to a variable.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the IntegralCalculator.
        Args:
            expression_str (str): The expression to integrate.
            variable_str (str): The variable with respect to which to integrate.
        """
        super().__init__(expression_str, variable_str)
        if self.variable is None:
            raise ValueError("Variable cannot be empty for integral calculation.")

    def calculate(self):
        """
        Performs the indefinite integration.
        Returns:
            sympy.Expr: The result of the integration.
        """
        # Perform the symbolic integration
        self.result = integrate(self.expression, self.variable)
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for integration.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given expression: ${self.expression}$",
            f"Variable of integration: ${self.variable}$",
            f"Applying the integration rules with respect to ${self.variable}$...",
            f"The integral is: ${self.result} + C$ (where C is the constant of integration)"
        ]
        return steps

