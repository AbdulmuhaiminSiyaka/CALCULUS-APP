# src/model/calculus_engine.py
from abc import ABC, abstractmethod
from sympy import sympify, Symbol, latex # <--- ENSURE THESE ARE HERE AND CORRECT

class CalculusOperation(ABC):
    """
    Abstract base class for all calculus operations.
    Defines the common interface for operations.
    """
    def __init__(self, expression_str: str, variable_str: str = 'x'):
        self.expression_str = expression_str
        self.variable_str = variable_str
        try:
            self.variable = Symbol(variable_str) # Correctly using Symbol
            self.expression = sympify(expression_str) # Correctly using sympify
        except (SyntaxError, TypeError, ValueError) as e:
            # Re-raise with a more specific message if parsing fails
            raise ValueError(f"Invalid expression '{expression_str}' or variable '{variable_str}': {e}")
        except Exception as e:
            # Catch any other unexpected errors during sympy parsing
            raise RuntimeError(f"An unexpected error occurred during SymPy parsing: {e}")


    @abstractmethod
    def calculate(self):
        """Performs the specific calculus calculation."""
        pass

    @abstractmethod
    def get_steps(self) -> list[str]:
        """Returns a list of strings explaining the steps."""
        pass

    def get_latex_expression(self) -> str:
        """Returns the LaTeX representation of the original expression."""
        return f"$${latex(self.expression)}$$"

    def get_latex_result(self, result) -> str:
        """Returns the LaTeX representation of the result."""
        return f"$${latex(result)}$$"