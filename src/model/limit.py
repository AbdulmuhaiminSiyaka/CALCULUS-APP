# src/model/limit.py

from sympy import limit, Symbol, S, sympify # Added sympify and S
from src.model.base_calculator import BaseCalculator

class Limit(BaseCalculator):
    """
    Calculates the limit of a given expression as a variable approaches a point.
    Supports one-sided limits.
    """
    def __init__(self, expression_str, variable_str, limit_point_str, limit_direction_str="Both"):
        """
        Initializes the Limit calculator.
        Args:
            expression_str (str): The expression for which to find the limit.
            variable_str (str): The variable approaching the limit point.
            limit_point_str (str): The point the variable approaches (can be 'oo' for infinity).
            limit_direction_str (str): The direction of approach ('Both', '+', '-').
        """
        super().__init__(expression_str, variable_str)
        if self.variable is None:
            raise ValueError("Variable cannot be empty for limit calculation.")
            
        try:
            # Handle infinity (oo) and negative infinity (-oo)
            if limit_point_str.lower() == 'oo':
                self.point = S.Infinity
            elif limit_point_str.lower() == '-oo':
                self.point = -S.Infinity
            else:
                self.point = sympify(limit_point_str)
        except Exception as e:
            raise ValueError(f"Invalid limit point: {e}")

        # Map direction string to SymPy's expected format
        if limit_direction_str == "+":
            self.direction = '+'
        elif limit_direction_str == "-":
            self.direction = '-'
        else: # "Both" or any other value
            self.direction = None # SymPy's default for two-sided limit

    def calculate(self):
        """
        Performs the limit calculation.
        Returns:
            sympy.Expr: The result of the limit evaluation.
        """
        # Perform the symbolic limit calculation
        # Modified: Only pass 'dir' argument if it's explicitly '+' or '-'
        if self.direction is not None:
            self.result = limit(self.expression, self.variable, self.point, dir=self.direction)
        else:
            # If direction is None ("Both"), let SymPy use its default behavior
            self.result = limit(self.expression, self.variable, self.point)
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for limit calculation.
        Returns:
            list: A list of strings explaining the steps.
        """
        direction_text = ""
        if self.direction == '+':
            direction_text = "from the right ($x \\to a^+$)"
        elif self.direction == '-':
            direction_text = "from the left ($x \\to a^-$)"
        else:
            direction_text = "from both sides"

        steps = [
            f"Given expression: ${self.expression}$",
            f"Variable: ${self.variable}$",
            f"Limit point: ${self.point}$",
            f"Direction of approach: {direction_text}",
            f"Applying the limit definition: $\\lim_{{{self.variable} \\to {self.point}}} {self.expression}$",
            f"The limit is: ${self.result}$"
        ]
        return steps

