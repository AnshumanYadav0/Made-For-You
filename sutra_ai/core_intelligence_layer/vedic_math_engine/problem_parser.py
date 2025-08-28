import re
from typing import Optional, Dict, Any

class ProblemParser:
    """
    Parses a mathematical problem string into its constituent components.
    For now, it is designed to handle simple arithmetic expressions
    with two integer operands and a single operator.

    Example:
        "98 * 97" -> {'operand1': 98, 'operator': '*', 'operand2': 97}
    """
    @staticmethod
    def parse(problem_string: str) -> Optional[Dict[str, Any]]:
        """
        Uses regular expressions to parse a simple arithmetic problem string.

        Args:
            problem_string: The mathematical problem to be parsed,
                            e.g., "123 + 45".

        Returns:
            A dictionary containing the parsed components ('operand1',
            'operator', 'operand2') if parsing is successful.
            Returns None if the string does not match the expected format.
        """
        # This regex captures two integer operands and the operator between them.
        # It is designed to be robust against varying amounts of whitespace.
        pattern = r"^\s*(\d+)\s*([*+\-/])\s*(\d+)\s*$"
        match = re.match(pattern, problem_string)

        if not match:
            return None

        operand1 = int(match.group(1))
        operator = match.group(2)
        operand2 = int(match.group(3))

        return {
            "operand1": operand1,
            "operator": operator,
            "operand2": operand2,
            "original_string": problem_string
        }
