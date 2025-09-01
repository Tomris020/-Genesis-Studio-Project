import unittest
import sys
import os

# Add the project root to the Python path to allow importing the agent
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from code_agent import CodeAgent

class TestCodeAgent(unittest.TestCase):

    def setUp(self):
        """Set up a new CodeAgent instance for each test."""
        self.agent = CodeAgent()

    def test_generate_code_simulation(self):
        """
        Test if the agent's _generate_code method returns a simulated success response.
        """
        command = {
            "command": "generate_code",
            "parameters": {"prompt": "a test function", "language": "python"}
        }
        response = self.agent.execute_command(command)

        # Check if the response indicates success
        self.assertEqual(response.get("status"), "success")
        self.assertEqual(response.get("command_executed"), "generate_code")

        # Check if the generated code is present and looks like the simulation
        data = response.get("data", {})
        self.assertIn("generated_code", data)
        self.assertIn("# Generated python code for: a test function", data["generated_code"])
        self.assertIn("print('Hello from generated code!')", data["generated_code"])

    def test_unknown_command(self):
        """
        Test if the agent returns an error for an unknown command.
        """
        command = {
            "command": "non_existent_command",
            "parameters": {}
        }
        response = self.agent.execute_command(command)

        # Check if the response indicates an error
        self.assertEqual(response.get("status"), "error")
        self.assertEqual(response.get("error_code"), "UNKNOWN_COMMAND")

if __name__ == '__main__':
    unittest.main()
