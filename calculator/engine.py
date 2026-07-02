import math
import re

def calculate(expression: str) -> str:
    """
    Evaluates safe mathematical expressions with standard operators.
    Handles square roots (√) and percentages (%).
    """
    if not expression.strip():
        return "0"

    # Normalize symbols
    expr = expression.replace('×', '*').replace('÷', '/')

    # Convert percentage expressions, e.g., '50%' -> '(50/100)'
    expr = re.sub(r'(\d+(\.\d+)?)%', r'(\1/100)', expr)

    # Convert square root expressions, e.g., '√9' -> 'math.sqrt(9)'
    expr = re.sub(r'√(\d+(\.\d+)?)', r'math.sqrt(\1)', expr)

    # Strict character sanitization for security
    # Ensure only digits, basic math symbols, dots, parentheses, and math.sqrt are parsed
    test_expr = expr.replace('math.sqrt', '')
    if not re.match(r'^[0-9+\-*/().\s]*$', test_expr):
        return "Error"

    try:
        # Restrict standard scope execution for safety
        allowed_globals = {"math": math}
        result = eval(expr, {"__builtins__": None}, allowed_globals)
        
        if result is None:
            return "Error"
            
        if isinstance(result, float):
            result = round(result, 10)  # Avoid precision issues
            if result.is_integer():
                result = int(result)
                
        return str(result)
    except ZeroDivisionError:
        return "Error: Div by 0"
    except Exception:
        return "Error"
