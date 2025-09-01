# master_supervisor.py
import json
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class MasterSupervisor:
    def __init__(self, code_agent=None):
        logger.info("Master Supervisor initialized.")
        self.code_agent = code_agent # Master Supervisor might use Code Agent for error analysis
        self.error_log = [] # To log all errors for future analysis and evolution

    def report_error(self, error_report: dict) -> dict:
        """
        Receives an error report from an agent, analyzes it, and proposes an action.
        """
        logger.error(f"Error reported to Master Supervisor: {json.dumps(error_report)}")
        error_report["timestamp"] = datetime.now().isoformat()
        self.error_log.append(error_report)

        analysis_report = self._analyze_error(error_report)
        
        # Master Supervisor sends analysis and suggested action back to Orchestrator
        return {
            "status": "error_analysis",
            "original_error": error_report,
            "analysis_report": analysis_report,
            "message": analysis_report.get("summary", "Fout geanalyseerd.")
        }

    def _analyze_error(self, error_report: dict) -> dict:
        """
        Analyzes the error report to determine root cause and suggest action.
        (Placeholder for complex analysis logic)
        """
        source_agent = error_report.get("source_agent")
        error_code = error_report.get("error_code")
        message = error_report.get("message")
        details = error_report.get("details", {})

        analysis = {
            "severity": "info",
            "root_cause": "Onbekende foutoorzaak.",
            "suggested_action": "escalate_to_user",
            "action_parameters": {"user_message": f"Er is een onbekende fout opgetreden: {message}"},
            "summary": "Onbekende fout."
        }

        if source_agent == "sigrok_cli_agent":
            if error_code == "DEVICE_NOT_FOUND":
                analysis["severity"] = "critical"
                analysis["root_cause"] = "Het opgegeven apparaat is niet aangesloten of niet herkend door Sigrok-CLI."
                analysis["suggested_action"] = "escalate_to_user"
                analysis["action_parameters"] = {"user_message": f"Fout: {message}. Controleer of het apparaat correct is aangesloten en ingeschakeld."}
                analysis["summary"] = "Sigrok-CLI apparaat niet gevonden."
            elif error_code == "CLI_ERROR":
                analysis["severity"] = "warning"
                analysis["root_cause"] = f"Algemene Sigrok-CLI fout: {message}."
                analysis["suggested_action"] = "escalate_to_user" # Or retry with different params
                analysis["action_parameters"] = {"user_message": f"Sigrok-CLI fout: {message}. Details: {details}"}
                analysis["summary"] = "Sigrok-CLI commando mislukt."
        elif source_agent == "code_agent":
            if error_code == "COMPILATION_ERROR" and self.code_agent:
                analysis["severity"] = "warning"
                analysis["root_cause"] = "De Code Agent heeft syntactisch incorrecte code gegenereerd."
                analysis["suggested_action"] = "generate_fix"
                analysis["action_parameters"] = {
                    "code_to_fix": details.get("code_snippet", ""),
                    "error_message": message,
                    "context": details
                }
                analysis["summary"] = "Code Agent generatie fout, probeer fix te genereren."
            elif error_code == "MISSING_PARAMETERS":
                analysis["severity"] = "warning"
                analysis["root_cause"] = "Ontbrekende parameters voor Code Agent commando."
                analysis["suggested_action"] = "escalate_to_user"
                analysis["action_parameters"] = {"user_message": f"Code Agent fout: {message}."}
                analysis["summary"] = "Code Agent mist parameters."

        logger.info(f"Error analysis completed: {json.dumps(analysis)}")
        return analysis

# Example usage (for testing purposes)
if __name__ == "__main__":
    supervisor = MasterSupervisor()

    # Simulate a device not found error from Sigrok-CLI Agent
    sigrok_error = {
        "status": "error",
        "source_agent": "sigrok_cli_agent",
        "command_executed": "acquire_data",
        "error_code": "DEVICE_NOT_FOUND",
        "message": "Apparaat 'logic_analyzer_1' niet gevonden."
    }
    analysis_report = supervisor.report_error(sigrok_error)
    print(json.dumps(analysis_report, indent=2))

    # Simulate a compilation error from Code Agent
    code_error = {
        "status": "error",
        "source_agent": "code_agent",
        "command_executed": "generate_code",
        "error_code": "COMPILATION_ERROR",
        "message": "Syntax error in generated Python code.",
        "details": {"line": 5, "column": 10, "error_text": "IndentationError", "code_snippet": "def test:\n    pass"}
    }
    analysis_report_code = supervisor.report_error(code_error)
    print(json.dumps(analysis_report_code, indent=2))
