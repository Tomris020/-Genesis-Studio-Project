import unittest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from master_supervisor import MasterSupervisor
from code_agent import CodeAgent

class TestMasterSupervisor(unittest.TestCase):

    def setUp(self):
        """Set up a new MasterSupervisor instance for each test."""
        # The supervisor can optionally use a code_agent for analysis
        self.code_agent = CodeAgent()
        self.supervisor = MasterSupervisor(code_agent=self.code_agent)

    def test_sigrok_device_not_found_error(self):
        """
        Test analysis of a DEVICE_NOT_FOUND error from the Sigrok agent.
        """
        sigrok_error = {
            "status": "error",
            "source_agent": "sigrok_cli_agent",
            "error_code": "DEVICE_NOT_FOUND",
            "message": "Apparaat niet gevonden."
        }
        analysis = self.supervisor.report_error(sigrok_error)
        analysis_report = analysis.get("analysis_report", {})

        self.assertEqual(analysis_report.get("severity"), "critical")
        self.assertEqual(analysis_report.get("root_cause"), "Het opgegeven apparaat is niet aangesloten of niet herkend door Sigrok-CLI.")
        self.assertEqual(analysis_report.get("suggested_action"), "escalate_to_user")

    def test_code_agent_compilation_error(self):
        """
        Test analysis of a COMPILATION_ERROR from the Code agent.
        """
        code_error = {
            "status": "error",
            "source_agent": "code_agent",
            "error_code": "COMPILATION_ERROR",
            "message": "Syntax error.",
            "details": {"code_snippet": "def test:"}
        }
        analysis = self.supervisor.report_error(code_error)
        analysis_report = analysis.get("analysis_report", {})

        self.assertEqual(analysis_report.get("severity"), "warning")
        self.assertEqual(analysis_report.get("root_cause"), "De Code Agent heeft syntactisch incorrecte code gegenereerd.")
        self.assertEqual(analysis_report.get("suggested_action"), "generate_fix")
        self.assertIn("code_to_fix", analysis_report.get("action_parameters", {}))

    def test_unknown_error(self):
        """
        Test analysis of a generic or unknown error.
        """
        unknown_error = {
            "status": "error",
            "source_agent": "unknown_agent",
            "error_code": "SOME_ERROR",
            "message": "Something went wrong."
        }
        analysis = self.supervisor.report_error(unknown_error)
        analysis_report = analysis.get("analysis_report", {})

        self.assertEqual(analysis_report.get("severity"), "info")
        self.assertEqual(analysis_report.get("root_cause"), "Onbekende foutoorzaak.")
        self.assertEqual(analysis_report.get("suggested_action"), "escalate_to_user")

if __name__ == '__main__':
    unittest.main()
