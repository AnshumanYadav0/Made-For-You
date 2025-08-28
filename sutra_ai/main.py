from sutra_ai.core_intelligence_layer.vedic_math_engine.engine import VedicMathEngine
from typing import Dict, Any

class SutraAI:
    """
    The main class for the SUTRA AI system.
    This class orchestrates the different layers of the application,
    from user interaction to core intelligence and data retrieval.
    """

    def __init__(self):
        """
        Initializes the SUTRA AI system.
        - Load configurations
        - Initialize layers (UX, Interaction, Core, Knowledge)
        """
        print("Initializing SUTRA AI...")
        # Define the path to the knowledge base
        sutras_filepath = "sutra_ai/knowledge_database_layer/vedic_sutra_database/sutras.json"
        # Initialize the Vedic Math Engine
        self.math_engine = VedicMathEngine(sutras_filepath)
        print("SUTRA AI Initialized Successfully.")

    def _print_solution(self, solution: Dict[str, Any]):
        """Helper function to print the solution in a readable format."""
        if "error" in solution:
            print(f"Error: {solution['error']}")
        else:
            print("\n--- Step-by-Step Vedic Solution ---")
            for step in solution.get('steps', []):
                print(step)
            print("-----------------------------------")


    def start_interactive_session(self):
        """
        Starts the main interactive loop for the user.
        """
        print("\nWelcome to SUTRA: The Vedic Reasoning Assistant.")
        print("नमस्ते! मैं 'सूत्र' हूँ, आपका वैदिक तर्क सहायक।")
        print("You can ask me a math problem like '98 * 97' or '75 * 75'.")
        print("Type 'exit' to end the session.")

        while True:
            user_input = input("\n> ")
            if user_input.lower() == 'exit':
                print("धन्यवाद! Thank you for using SUTRA.")
                break

            # Process the input through the Vedic Math Engine
            solution = self.math_engine.solve(user_input)
            self._print_solution(solution)

if __name__ == "__main__":
    sutra_ai_instance = SutraAI()
    sutra_ai_instance.start_interactive_session()
