# orchestrator.py
import os
import json
import logging

# Import the agents
from sigrok_cli_agent import SigrokCLIAgent
from code_agent import CodeAgent
from master_supervisor import MasterSupervisor

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class Orchestrator:
    def __init__(self):
        logger.info("Orchestrator initialized.")
        # Initialize agents
        self.sigrok_cli_agent = SigrokCLIAgent()
        self.code_agent = CodeAgent()
        # Pass the code_agent to the master_supervisor for error analysis
        self.master_supervisor = MasterSupervisor(code_agent=self.code_agent)
        self.terminal_type = self._detect_terminal_type()
        logger.info(f"Detected terminal type: {self.terminal_type}")

    def _detect_terminal_type(self) -> str:
        term_program = os.getenv('TERM_PROGRAM')
        term = os.getenv('TERM')

        if term_program == 'vscode':
            return "VS Code"
        elif term_program:
            return f"Unknown Program ({term_program})"
        elif term:
            return f"Generic Terminal ({term})"
        else:
            return "Unknown"

    def process_user_request(self, request: str) -> str:
        """
        Processes a natural language request from the user,
        interprets intent, and dispatches to appropriate agents.
        """
        logger.info(f"Processing user request: '{request}'")
        request_lower = request.lower()

        # --- Sigrok-CLI Agent Commands ---
        if "list devices" in request_lower or "show devices" in request_lower:
            command = {"command": "list_devices"}
            response = self._send_command_to_agent("sigrok_cli_agent", command)
            if response.get("status") == "success":
                devices = response.get("data", {}).get("devices")
                if devices:
                    device_list = ", ".join([f"{d['name']} (ID: {d['id']})" for d in devices])
                    return f"Beschikbare apparaten: {device_list}."
                else:
                    return "Geen apparaten gevonden."
            else:
                return f"Fout bij het ophalen van apparaten: {response.get('message')}"

        elif "acquire data" in request_lower or "capture data" in request_lower:
            # This is a simplified example. In a real scenario, Grok-1 would extract parameters.
            # For now, we hardcode some parameters for demonstration.
            command = {
                "command": "acquire_data",
                "parameters": {
                    "device_id": "demo", # Assuming 'demo' device for testing
                    "channels": [0, 1],
                    "duration_ms": 100
                }
            }
            response = self._send_command_to_agent("sigrok_cli_agent", command)
            if response.get("status") == "success":
                return f"Data succesvol vastgelegd naar {response.get('data', {}).get('captured_file_path')}."
            else:
                return f"Fout bij het vastleggen van data: {response.get('message')}"

        # --- Code Agent Commands ---
        elif "generate code" in request_lower or "write code" in request_lower:
            # Again, simplified. Grok-1 would extract prompt and language.
            prompt = request.replace("generate code", "").replace("write code", "").strip()
            if not prompt:
                prompt = "a Python function to add two numbers" # Default prompt
            
            command = {
                "command": "generate_code",
                "parameters": {"prompt": prompt, "language": "python"}
            }
            response = self._send_command_to_agent("code_agent", command)
            if response.get("status") == "success":
                return f"Code succesvol gegenereerd:\n```python\n{response.get('data', {}).get('generated_code')}\n```"
            else:
                return f"Fout bij het genereren van code: {response.get('message')}"

        elif "analyze code" in request_lower:
            # Simplified. Grok-1 would extract code and analysis type.
            code_to_analyze = "def example():\n    pass" # Placeholder code
            command = {
                "command": "analyze_code",
                "parameters": {"code": code_to_analyze, "analysis_type": "bug_detection"}
            }
            response = self._send_command_to_agent("code_agent", command)
            if response.get("status") == "success":
                return f"Code-analyse voltooid: {response.get('data', {}).get('analysis_report', {}).get('summary')}"
            else:
                return f"Fout bij code-analyse: {response.get('message')}"

        # --- Default Response ---
        else:
            return f"Orchestrator: Ik begrijp uw verzoek '{request}' niet. Kunt u specifieker zijn?"

    def _send_command_to_agent(self, agent_name: str, command: dict) -> dict:
        """
        Sends a command to a specific agent and returns its response.
        """
        logger.info(f"Sending command to {agent_name}: {json.dumps(command)}")
        
        response = {}
        try:
            if agent_name == "sigrok_cli_agent":
                response = self.sigrok_cli_agent.execute_command(command)
            elif agent_name == "code_agent":
                response = self.code_agent.execute_command(command)
            else:
                response = {"status": "error", "message": "Unknown agent."}
        except Exception as e:
            # Catch any unexpected errors from agent execution
            response = {
                "status": "error",
                "command_executed": command.get("command", "unknown"),
                "error_code": "ORCHESTRATOR_AGENT_EXECUTION_ERROR",
                "message": f"Fout bij uitvoeren commando op agent {agent_name}: {str(e)}",
                "details": {"exception": str(e)}
            }
            
        # If agent returns an error, report it to Master Supervisor
        if response.get("status") == "error":
            error_report = response.copy()
            error_report["source_agent"] = agent_name # Add source agent info
            analysis_result = self.master_supervisor.report_error(error_report)
            # Orchestrator can decide what to do with analysis_result (e.g., retry, escalate)
            logger.info(f"Master Supervisor analysis for {agent_name} error: {json.dumps(analysis_result)}")
            # For now, just return the original error response
            return response
        else:
            return response

# Example usage (for testing purposes)
if __name__ == "__main__":
    orchestrator = Orchestrator()
    
    print("\n--- Test 1: List devices ---")
    user_query_1 = "Can you list the available devices?"
    print(f"User: {user_query_1}")
    orchestrator_response_1 = orchestrator.process_user_request(user_query_1)
    print(f"Orchestrator: {orchestrator_response_1}")

    print("\n--- Test 2: Acquire data ---")
    user_query_2 = "Please acquire some data."
    print(f"User: {user_query_2}")
    orchestrator_response_2 = orchestrator.process_user_request(user_query_2)
    print(f"Orchestrator: {orchestrator_response_2}")

    print("\n--- Test 3: Generate Python code ---")
    user_query_3 = "Generate code for a simple web server."
    print(f"User: {user_query_3}")
    orchestrator_response_3 = orchestrator.process_user_request(user_query_3)
    print(f"Orchestrator: {orchestrator_response_3}")

    print("\n--- Test 4: Analyze code ---")
    user_query_4 = "Analyze this code for bugs."
    print(f"User: {user_query_4}")
    orchestrator_response_4 = orchestrator.process_user_request(user_query_4)
    print(f"Orchestrator: {orchestrator_response_4}")

    print("\n--- Test 5: Unknown request ---")
    user_query_5 = "What is the weather like today?"
    print(f"User: {user_query_5}")
    orchestrator_response_5 = orchestrator.process_user_request(user_query_5)
    print(f"Orchestrator: {orchestrator_response_5}")
