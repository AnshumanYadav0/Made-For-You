from .problem_parser import ProblemParser
from .sutra_selector import SutraSelector
from .solution_generator import SolutionGenerator
from typing import Dict, Any, Optional

class VedicMathEngine:
    """
    The central controller (facade) for the Vedic Math Engine.
    This class orchestrates the entire process from parsing a raw problem
    string to generating a step-by-step solution.
    """
    def __init__(self, sutras_filepath: str):
        """
        Initializes the engine and its underlying components.

        Args:
            sutras_filepath: The path to the JSON file containing sutra definitions.
                             This path is passed down to the SutraSelector.
        """
        self.parser = ProblemParser()
        self.selector = SutraSelector(sutras_filepath)
        self.generator = SolutionGenerator()

    def solve(self, problem_string: str) -> Dict[str, Any]:
        """
        The main public method to solve a mathematical problem using Vedic methods.

        Args:
            problem_string: The raw mathematical problem as a string, e.g., "98 * 97".

        Returns:
            A dictionary containing the solution, including the answer and detailed
            steps. If any part of the process fails, it returns a dictionary
            with an 'error' key explaining the failure.
        """
        # Step 1: Parse the raw string into a structured format.
        parsed_problem = self.parser.parse(problem_string)
        if not parsed_problem:
            return {"error": "Invalid problem format. Please use a format like 'number operator number'."}

        # Step 2: Select a suitable Vedic sutra for the parsed problem.
        selected_sutra = self.selector.select_sutra(parsed_problem)
        if not selected_sutra:
            # Here, we can fall back to a conventional solution if desired.
            # For now, we'll just report that no sutra was found.
            return {"error": "No suitable Vedic sutra was found in our database for this problem."}

        # Step 3: Generate the solution using the selected sutra.
        # We inject the sutra's name into the problem dict to make explanations more descriptive.
        parsed_problem['sutra_name'] = selected_sutra['name']
        solution = self.generator.generate_solution(parsed_problem, selected_sutra)

        if not solution:
            return {"error": "A suitable sutra was found, but its implementation is not yet available."}

        return solution
