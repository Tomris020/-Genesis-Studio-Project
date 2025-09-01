import unittest
from unittest.mock import patch, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from orchestrator import Orchestrator

@patch('orchestrator.MasterSupervisor')
@patch('orchestrator.CodeAgent')
@patch('orchestrator.SigrokCLIAgent')
class TestOrchestrator(unittest.TestCase):

    # Arguments are passed from the decorators, bottom-up.
    def test_process_list_devices_request(self, MockSigrokAgent, MockCodeAgent, MockSupervisor):
        mock_sigrok_instance = MockSigrokAgent.return_value
        mock_sigrok_instance.execute_command.return_value = {
            "status": "success", "data": {"devices": [{"name": "DemoDevice", "id": "demo"}]}
        }
        orchestrator = Orchestrator()
        response = orchestrator.process_user_request("show devices")
        mock_sigrok_instance.execute_command.assert_called_once_with({"command": "list_devices"})
        MockCodeAgent.return_value.execute_command.assert_not_called()
        self.assertIn("DemoDevice", response)

    def test_process_generate_code_request(self, MockSigrokAgent, MockCodeAgent, MockSupervisor):
        mock_code_instance = MockCodeAgent.return_value
        mock_code_instance.execute_command.return_value = {
            "status": "success", "data": {"generated_code": "print('hello')"}
        }
        orchestrator = Orchestrator()
        response = orchestrator.process_user_request("generate code")
        mock_code_instance.execute_command.assert_called_once()
        MockSigrokAgent.return_value.execute_command.assert_not_called()
        self.assertIn("print('hello')", response)

    def test_unknown_request(self, MockSigrokAgent, MockCodeAgent, MockSupervisor):
        orchestrator = Orchestrator()
        response = orchestrator.process_user_request("what is the weather?")
        MockSigrokAgent.return_value.execute_command.assert_not_called()
        MockCodeAgent.return_value.execute_command.assert_not_called()
        self.assertIn("Ik begrijp uw verzoek", response)

    def test_agent_error_reporting_to_supervisor(self, MockSigrokAgent, MockCodeAgent, MockSupervisor):
        mock_sigrok_instance = MockSigrokAgent.return_value
        mock_supervisor_instance = MockSupervisor.return_value
        
        # FIX: Configure the mock supervisor to return a JSON-serializable dict
        mock_supervisor_instance.report_error.return_value = {"analysis": "done"}
        
        error_response = {"status": "error", "message": "Device not found"}
        mock_sigrok_instance.execute_command.return_value = error_response
        
        orchestrator = Orchestrator()
        response = orchestrator.process_user_request("list devices")

        mock_supervisor_instance.report_error.assert_called_once()
        reported_error = mock_supervisor_instance.report_error.call_args[0][0]
        self.assertEqual(reported_error['message'], "Device not found")
        self.assertIn("Fout bij het ophalen van apparaten", response)

if __name__ == '__main__':
    unittest.main()
