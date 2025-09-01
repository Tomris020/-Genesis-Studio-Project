import unittest
from unittest.mock import patch, MagicMock
import sys
import os
import subprocess

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sigrok_cli_agent import SigrokCLIAgent

class TestSigrokCliAgent(unittest.TestCase):

    def setUp(self):
        self.agent = SigrokCLIAgent()

    @patch('sigrok_cli_agent.subprocess.run')
    def test_list_devices_success(self, mock_run):
        """Test successful listing of devices."""
        # Configure the mock to simulate a successful run
        mock_output = "ID: demo - Demo device (demo)\nID: another - Another device (demo)"
        mock_run.return_value = subprocess.CompletedProcess(
            args=['sigrok-cli', '--list-devices'],
            returncode=0,
            stdout=mock_output,
            stderr=''
        )

        response = self.agent.execute_command({"command": "list_devices"})

        # Assertions
        mock_run.assert_called_once_with(['sigrok-cli', '--list-devices'], capture_output=True, text=True, check=True)
        self.assertEqual(response['status'], 'success')
        self.assertEqual(len(response['data']['devices']), 2)
        self.assertEqual(response['data']['devices'][0]['id'], 'demo')
        self.assertEqual(response['data']['devices'][1]['name'], 'Another device')

    @patch('sigrok_cli_agent.subprocess.run')
    def test_acquire_data_success(self, mock_run):
        """Test successful data acquisition."""
        # Configure the mock
        mock_run.return_value = subprocess.CompletedProcess(
            args=[], returncode=0, stdout='', stderr=''
        )

        command = {
            "command": "acquire_data",
            "parameters": {
                "device_id": "demo",
                "channels": ["D0", "D1"],
                "duration_ms": 100
            }
        }
        response = self.agent.execute_command(command)

        # Assertions
        expected_call_args = [
            'sigrok-cli', '--device', 'demo', '--channels', 'D0,D1',
            '--time', '100', '-o', 'captured_data_demo_100ms.sr'
        ]
        mock_run.assert_called_once_with(expected_call_args, capture_output=True, text=True, check=True)
        self.assertEqual(response['status'], 'success')
        self.assertIn('captured_file_path', response['data'])

    @patch('sigrok_cli_agent.subprocess.run')
    def test_cli_error(self, mock_run):
        """Test handling of a CalledProcessError from subprocess."""
        # Configure the mock to raise an error
        mock_run.side_effect = subprocess.CalledProcessError(
            returncode=1,
            cmd=['sigrok-cli', '--list-devices'],
            stderr='Device not found'
        )

        response = self.agent.execute_command({"command": "list_devices"})

        # Assertions
        self.assertEqual(response['status'], 'error')
        self.assertEqual(response['error_code'], 'CLI_ERROR')
        self.assertIn('Device not found', str(response['message']))

if __name__ == '__main__':
    unittest.main()
