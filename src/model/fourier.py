# src/model/fourier.py

from sympy import fourier_transform, inverse_fourier_transform, Symbol, pi, I, exp, simplify, Abs
from src.model.base_calculator import BaseCalculator

class FourierTransform(BaseCalculator):
    """
    Calculates the Fourier Transform of a given expression.
    Defaults to 't' for time variable and 'omega' for angular frequency if not specified.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the FourierTransform calculator.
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
                # If expression doesn't contain 't', it's fine, just use the original sympified
                pass


        # Define the frequency variables for output
        self.angular_frequency_variable = Symbol('omega') # For F(omega)
        self.ordinary_frequency_variable = Symbol('f')   # For F(f)

    def calculate(self):
        """
        Performs the Fourier Transform.
        Returns:
            dict: A dictionary containing 'angular_expr' and 'ordinary_expr' results.
        """
        # Fourier Transform (angular frequency convention: F(omega) = integral(f(t)*exp(-I*omega*t), t, -oo, oo))
        # Removed 'transform_parameter' as it's not supported in this SymPy version.
        raw_angular_expr = fourier_transform(self.expression, self.variable, self.angular_frequency_variable)
        
        # Convert to ordinary frequency convention: F(f) = integral(f(t)*exp(-I*2*pi*f*t), t, -oo, oo)
        # This is done by substituting omega = 2*pi*f
        raw_ordinary_expr = raw_angular_expr.subs(self.angular_frequency_variable, 2 * pi * self.ordinary_frequency_variable)
        
        # Apply simplification for cleaner output
        self.angular_expr = simplify(raw_angular_expr)
        self.ordinary_expr = simplify(raw_ordinary_expr)
        
        return {
            'angular_expr': self.angular_expr,
            'ordinary_expr': self.ordinary_expr
        }

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for Fourier Transform.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given time-domain expression: ${self.expression}$",
            f"Original variable: ${self.variable}$",
            "Applying the Fourier Transform integral definition (using $e^{-i\\omega t}$ convention):", # Adjusted step text
            "For angular frequency $\\omega$: $F(\\omega) = \\int_{-\\infty}^{\\infty} f(t) e^{-i\\omega t} dt$",
            "For ordinary frequency $f$: $F(f) = \\int_{-\\infty}^{\\infty} f(t) e^{-i2\\pi f t} dt$",
            f"The Fourier Transform (angular frequency) is: ${self.angular_expr}$",
            f"The Fourier Transform (ordinary frequency) is: ${self.ordinary_expr}$"
        ]
        return steps

class InverseFourierTransform(BaseCalculator):
    """
    Calculates the Inverse Fourier Transform of a given expression.
    Defaults to 'omega' for frequency variable and 't' for time if not specified.
    """
    def __init__(self, expression_str, variable_str):
        """
        Initializes the InverseFourierTransform calculator.
        Args:
            expression_str (str): The frequency-domain expression to transform.
            variable_str (str): The original frequency-domain variable (e.g., 'omega' or 'f').
                                If empty, 'omega' is assumed.
        """
        super().__init__(expression_str, variable_str)
        # Default frequency variable if not provided
        if self.variable is None:
            self.variable = Symbol('omega')
            # Re-sympify expression with 'omega' if it was parsed without it
            try:
                self.expression = sympify(expression_str, evaluate=False).subs(Symbol('omega'), self.variable)
            except Exception:
                pass # If expression doesn't contain 'omega', it's fine

        # Define the time variable for output
        self.transform_variable = Symbol('t')

    def calculate(self):
        """
        Performs the Inverse Fourier Transform.
        Returns:
            sympy.Expr: The result of the inverse transform.
        """
        # SymPy's inverse_fourier_transform expects an angular frequency variable.
        # If the user provided 'f' as the variable, we need to convert the expression
        # from ordinary frequency 'f' to angular frequency 'omega' for SymPy.
        
        # Define a temporary angular frequency symbol
        omega_sym = Symbol('omega')
        
        # Determine the expression to pass to inverse_fourier_transform
        if self.variable == Symbol('f'):
            # If input variable is 'f', substitute f = omega / (2*pi) to get expression in terms of omega
            expr_for_sympy = self.expression.subs(self.variable, omega_sym / (2 * pi))
            # The frequency variable for SymPy's function is now omega_sym
            sympy_freq_var = omega_sym
        else:
            # If input variable is already 'omega' (or default), use it directly
            expr_for_sympy = self.expression
            sympy_freq_var = self.variable # This will be omega or whatever user provided

        # Inverse Fourier Transform (from angular frequency convention)
        # Removed 'transform_parameter' as it's not supported in this SymPy version.
        raw_result = inverse_fourier_transform(expr_for_sympy, sympy_freq_var, self.transform_variable)
        
        # Apply simplification for cleaner output
        self.result = simplify(raw_result)
        return self.result

    def get_steps(self):
        """
        Provides a basic step-by-step explanation for Inverse Fourier Transform.
        Returns:
            list: A list of strings explaining the steps.
        """
        steps = [
            f"Given frequency-domain expression: ${self.expression}$",
            f"Original frequency variable: ${self.variable}$",
            "Applying the Inverse Fourier Transform integral definition (using $e^{i\\omega t}$ convention and $1/(2\\pi)$ normalization):", # Adjusted step text
            "$f(t) = \\frac{{1}}{{2\\pi}} \\int_{-\\infty}^{\\infty} F(\\omega) e^{{i\\omega t}} d\\omega$",
            f"The Inverse Fourier Transform is: ${self.result}$"
        ]
        return steps
