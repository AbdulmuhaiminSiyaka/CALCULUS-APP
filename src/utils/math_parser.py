# src/utils/math_parser.py
from sympy import sympify, Symbol

class MathParser:
    """Utility class for parsing and validating mathematical expressions.
    Currently simple, but can be expanded for more complex parsing needs.
    """

    @staticmethod
    def is_valid_expression(expression_str: str) -> bool:
        """Checks if a string is a valid SymPy expression."""
        try:
            sympify(expression_str)
            return True
        except (SyntaxError, TypeError, ValueError):
            return False

    @staticmethod
    def get_symbols(expression_str: str) -> list[str]:
        """Extracts free symbols from an expression string."""
        try:
            expr = sympify(expression_str)
            return [str(s) for s in expr.free_symbols]
        except (SyntaxError, TypeError, ValueError):
            return []