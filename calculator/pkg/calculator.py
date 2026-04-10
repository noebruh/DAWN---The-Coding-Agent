class Calculator:
    def __init__(self):
        self.operators = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        # Corrected precedence: higher number means higher precedence
        self.precedence = {
            "+": 1,
            "-": 1,
            "*": 2,
            "/": 2,
        }

    def evaluate(self, expression):
        if not expression or expression.isspace():
            return None
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens):
        values = []
        operators = []

        i = 0
        while i < len(tokens):
            token = tokens[i]

            # Check if token is a number (integer or float, including negative)
            if token.replace('.', '', 1).lstrip('-').isdigit() or (token.startswith('-') and token[1:].replace('.', '', 1).isdigit()):
                try:
                    values.append(float(token))
                except ValueError:
                    raise ValueError(f"invalid number format: {token}")
            elif token in self.operators:
                # While operator stack is not empty, and the top operator is not '(',
                # and the precedence of the top operator is greater than or equal to the current token's precedence
                while (
                    operators
                    and operators[-1] != '('
                    and self.precedence.get(operators[-1], 0) >= self.precedence.get(token, 0)
                ):
                    self._apply_operator(operators, values)
                operators.append(token)
            elif token == '(':
                operators.append(token)
            elif token == ')':
                while operators and operators[-1] != '(':
                    self._apply_operator(operators, values)
                if operators and operators[-1] == '(':
                    operators.pop()  # Pop the '('
                else:
                    raise ValueError("Mismatched parentheses")
            else:
                 raise ValueError(f"invalid token: {token}")
            i += 1

        # Apply remaining operators
        while operators:
            if operators[-1] == '(':
                raise ValueError("Mismatched parentheses")
            self._apply_operator(operators, values)

        if len(values) != 1:
            # This case should ideally not be reached if the expression is valid
            # and all operators have been applied correctly.
            raise ValueError("Invalid expression: could not reduce to a single value.")

        return values[0]

    def _apply_operator(self, operators, values):
        if not operators:
            raise ValueError("Operator stack is empty, cannot apply operator.")

        operator = operators.pop()

        # Ensure the operator is one we know
        if operator not in self.operators:
            raise ValueError(f"Unknown operator encountered: {operator}")

        if len(values) < 2:
            raise ValueError(f"Not enough operands for operator '{operator}'")

        b = values.pop()
        a = values.pop()

        # Perform the operation
        operation = self.operators[operator]
        try:
            result = operation(a, b)
            values.append(result)
        except ZeroDivisionError:
            raise ZeroDivisionError("Division by zero")
        except Exception as e:
            raise ValueError(f"Error during operation {a} {operator} {b}: {e}")
