import json
from typing import List, Dict, Any, Optional, Callable

class SutraSelector:
    """
    Selects an appropriate Vedic sutra for a given mathematical problem
    by checking a set of applicability rules defined for each sutra.
    """

    def __init__(self, sutras_filepath: str):
        """
        Initializes the SutraSelector by loading sutra definitions from a file.

        Args:
            sutras_filepath: Path to the JSON file containing the sutra definitions.
        """
        try:
            with open(sutras_filepath, 'r', encoding='utf-8') as f:
                self.sutras: List[Dict[str, Any]] = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Error loading sutras file: {e}")
            self.sutras = []

        # This maps the 'applicability' string from the JSON to a specific check method.
        self.applicability_checks: Dict[str, Callable[[Dict[str, Any]], bool]] = {
            "is_near_base_multiplication": self._is_near_base_multiplication,
            "is_squaring_ending_in_5": self._is_squaring_ending_in_5,
        }

    def select_sutra(self, parsed_problem: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Iterates through the available sutras and returns the first one that
        matches the applicability criteria for the given problem.

        Args:
            parsed_problem: A dictionary from the ProblemParser.

        Returns:
            The dictionary of the selected sutra, or None if no suitable sutra is found.
        """
        for sutra in self.sutras:
            check_name = sutra.get("applicability")
            if check_name:
                check_function = self.applicability_checks.get(check_name)
                # If a check function exists and it returns True, we've found our sutra.
                if check_function and check_function(parsed_problem):
                    return sutra
        return None

    def _get_base(self, n: int) -> int:
        """Helper to find the closest power of 10 for a number `n`."""
        if n < 10:
            return 10
        # A simple way to find the nearest power of 10 (e.g., for 98 -> 100, for 12 -> 10)
        l = 10** (len(str(n)) - 1)
        u = 10** len(str(n))
        return u if (u - n) < (n - l) else l

    def _is_near_base_multiplication(self, problem: Dict[str, Any]) -> bool:
        """
        Checks if the problem is a multiplication of two numbers near a common base.
        Example: 98 * 97 (common base 100)
        """
        if problem['operator'] != '*':
            return False

        op1 = problem['operand1']
        op2 = problem['operand2']

        base1 = self._get_base(op1)
        base2 = self._get_base(op2)

        # The rule is applicable if the numbers share the same base and are reasonably close to it.
        # We define "close" as being within 20% of the base value.
        is_close = abs(op1 - base1) < 0.2 * base1 and abs(op2 - base1) < 0.2 * base1

        return base1 == base2 and is_close

    def _is_squaring_ending_in_5(self, problem: Dict[str, Any]) -> bool:
        """
        Checks if the problem is to square a number that ends in 5.
        Example: 75 * 75
        """
        op1 = problem['operand1']
        op2 = problem['operand2']

        is_squaring = (problem['operator'] == '*') and (op1 == op2)
        ends_in_5 = str(op1).endswith('5')

        return is_squaring and ends_in_5
