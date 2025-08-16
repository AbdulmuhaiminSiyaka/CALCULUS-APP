# src/model/laplace.py

from sympy import laplace_transform, inverse_laplace_transform, Symbol, Heaviside, simplify, factor # Added factor
from src.model.base_calculator import BaseCalculator

class LaplaceTransform(BaseCalculator):
    """
    Calculates the Laplace Transform of a given expression.
    Defaults to 't' for time variable and 's' for Laplace variable if not specified.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the LaplaceTransform calculator.
        Args:
            expression_str (str): The expression to transform.
            variable_str (str): The original time-domain variable (e.g., 't').
                                If empty, 't' is assumed.
        """
        super().__init__(expression_str, variable_str)
        # Default time variable if not provided
        if self.variable is None:
            self.variable = Symbol('t')
            # Re-sympify expression with 't' if it was parsed without it
            try:
                self.expression = sympify(expression_str, evaluate=False).subs(Symbol('t'), self.variable)
            except Exception:
                pass # If expression doesn't contain 't', it's fine

        # Define the Laplace variable for output
        self.laplace_variable = Symbol('s')

    def calculate(self):
        """
        Performs the Laplace Transform.
        Returns:
            sympy.Expr: The result of the Laplace Transform.
        """
        # Laplace Transform (SymPy's laplace_transform returns (F(s), a, cond))
        # We are interested in F(s), which is the first element.
        # The 'noconds=True' argument ensures it only returns the transformed expression.
        raw_result = laplace_transform(self.expression, self.variable, self.laplace_variable, noconds=True)
        
        # Step 1: Simplify the raw result (e.g., convert complex form to real)
        simplified_result = simplify(raw_result)

        # Step 2: Attempt to factor the denominator for a more readable form
        # This is done by splitting into numerator and denominator, factoring the denominator,
        # and then recombining.
        numerator, denominator = simplified_result.as_numer_denom()
        factored_denominator = factor(denominator)
        
        # Reconstruct the result with the factored denominator
        self.result = numerator / factored_denominator
        
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for Laplace Transform.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given time-domain expression: ${self.expression}$",
            f"Original variable: ${self.variable}$",
            "Applying the Laplace Transform integral definition:",
            "$\\mathcal{{L}}\\{{f(t)}\\}(s) = \\int_{{0}}^{\\infty} f(t) e^{-st} dt$",
            f"The Laplace Transform is: ${self.result}$"
        ]
        return steps

class InverseLaplaceTransform(BaseCalculator):
    """
    Calculates the Inverse Laplace Transform of a given expression.
    Defaults to 's' for Laplace variable and 't' for time if not specified.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the InverseLaplaceTransform calculator.
        Args:
            expression_str (str): The Laplace-domain expression to transform.
            variable_str (str): The original Laplace-domain variable (e.g., 's').
                                If empty, 's' is assumed.
        """
        super().__init__(expression_str, variable_str)
        # Default Laplace variable if not provided
        if self.variable is None:
            self.variable = Symbol('s')
            # Re-sympify expression with 's' if it was parsed without it
            try:
                self.expression = sympify(expression_str, evaluate=False).subs(Symbol('s'), self.variable)
            except Exception:
                pass # If expression doesn't contain 's', it's fine

        # Define the time variable for output
        self.time_variable = Symbol('t')

    def calculate(self):
        """
        Performs the Inverse Laplace Transform.
        Returns:
            sympy.Expr: The result of the inverse transform.
        """
        # Inverse Laplace Transform (SymPy's inverse_laplace_transform)
        # It returns the transformed expression multiplied by Heaviside(t) for causality.
        raw_result = inverse_laplace_transform(self.expression, self.variable, self.time_variable)
        
        # Added simplification step for more readable output
        simplified_result = simplify(raw_result)

        # Attempt to factor the denominator for a more readable form
        numerator, denominator = simplified_result.as_numer_denom()
        factored_denominator = factor(denominator)
        
        # Reconstruct the result with the factored denominator
        self.result = numerator / factored_denominator
        
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for Inverse Laplace Transform.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given Laplace-domain expression: ${self.expression}$",
            f"Original variable: ${self.variable}$",
            "Applying the Inverse Laplace Transform definition...",
            f"The Inverse Laplace Transform is: ${self.result}$"
        ]
        return steps
