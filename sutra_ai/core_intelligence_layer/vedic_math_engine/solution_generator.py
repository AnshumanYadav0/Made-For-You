from typing import Dict, Any, Optional, List

class SolutionGenerator:
    """
    Generates a step-by-step solution for a given problem using a selected Vedic sutra.
    It contains the logic for applying each implemented sutra.
    """

    def __init__(self):
        """
        Initializes the generator by mapping sutra IDs from the JSON file
        to their specific implementation methods within this class.
        """
        self.sutra_implementations = {
            "Nikhilam": self._apply_nikhilam,
            "Ekadhikena": self._apply_ekadhikena,
        }

    def generate_solution(self, problem: Dict[str, Any], sutra: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Dispatches the problem to the correct sutra implementation method.

        Args:
            problem: The parsed problem dictionary from ProblemParser.
            sutra: The selected sutra dictionary from SutraSelector.

        Returns:
            A dictionary containing the final answer and a detailed, step-by-step
            explanation of the process. Returns None if the sutra is not implemented.
        """
        implementation_func = self.sutra_implementations.get(sutra["id"])
        if implementation_func:
            return implementation_func(problem)
        return None

    def _get_base(self, n: int) -> int:
        """Helper to find the closest power of 10 for a number `n`."""
        if n < 10:
            return 10
        l = 10 ** (len(str(n)) - 1)
        u = 10 ** len(str(n))
        return u if (u - n) < (n - l) else l

    def _apply_nikhilam(self, problem: Dict[str, Any]) -> Dict[str, Any]:
        """
        Applies the 'Nikhilam' sutra for multiplication of numbers near a base.
        Example: 98 * 97
        """
        num1 = problem['operand1']
        num2 = problem['operand2']
        base = self._get_base(num1)

        diff1 = num1 - base
        diff2 = num2 - base

        # The answer is composed of two parts
        left_part = num1 + diff2  # or num2 + diff1
        right_part = diff1 * diff2

        # The final answer is calculated by combining the parts relative to the base.
        # For base 100, the right part should have 2 digits.
        num_digits_in_base = len(str(base)) - 1
        answer = left_part * base + right_part

        steps = [
            f"Problem: {num1} * {num2}",
            f"Sutra Applied: {problem.get('sutra_name', 'Nikhilam Navatashcaramam Dashatah')}",
            f"The common base for {num1} and {num2} is {base}.",
            "Step 1: Find the differences (deviations) of the numbers from the base.",
            f"   - Deviation for {num1}: {num1} - {base} = {diff1}",
            f"   - Deviation for {num2}: {num2} - {base} = {diff2}",
            "Step 2: Calculate the Left Hand Side (LHS) of the answer.",
            f"   - LHS = (First Number + Second Number's Deviation) -> {num1} + ({diff2}) = {left_part}",
            "Step 3: Calculate the Right Hand Side (RHS) of the answer.",
            f"   - RHS = (Product of Deviations) -> ({diff1}) * ({diff2}) = {right_part}",
            f"Step 4: Combine the LHS and RHS. The RHS must have {num_digits_in_base} digits (same as zeros in base).",
            f"   - The result is {left_part} | {str(right_part).zfill(num_digits_in_base)}",
            f"Final Answer: {answer}"
        ]

        return {"answer": answer, "steps": steps}

    def _apply_ekadhikena(self, problem: Dict[str, Any]) -> Dict[str, Any]:
        """
        Applies the 'Ekadhikena Purvena' sutra for squaring numbers ending in 5.
        Example: 75 * 75
        """
        num = problem['operand1']

        previous_part = num // 10
        one_more = previous_part + 1

        left_part = previous_part * one_more
        right_part = 25  # 5 * 5 is always 25

        answer = int(str(left_part) + str(right_part))

        steps = [
            f"Problem: {num}² ({num} * {num})",
            f"Sutra Applied: {problem.get('sutra_name', 'Ekadhikena Purvena')}",
            "This sutra is ideal for squaring numbers ending in 5.",
            "Step 1: Identify the 'previous part' (the digits before the 5).",
            f"   - For {num}, the previous part is {previous_part}.",
            "Step 2: Calculate 'one more than the previous one'.",
            f"   - {previous_part} + 1 = {one_more}.",
            "Step 3: Calculate the Left Hand Side (LHS) of the answer by multiplying these two parts.",
            f"   - LHS = {previous_part} * {one_more} = {left_part}.",
            "Step 4: The Right Hand Side (RHS) of the answer is always 5 * 5 = 25.",
            "Step 5: Combine the LHS and RHS to get the final answer.",
            f"   - {left_part} | {right_part}",
            f"Final Answer: {answer}"
        ]

        return {"answer": answer, "steps": steps}
