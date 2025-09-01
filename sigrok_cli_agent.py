# sigrok_cli_agent.py
import json
import logging
import subprocess

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SigrokCLIAgent:
    def __init__(self):
        logger.info("Sigrok-CLI Agent initialized.")

    def execute_command(self, command: dict) -> dict:
        """
        Executes a sigrok-cli command based on the structured input.
        """
        cmd_name = command.get("command")
        params = command.get("parameters", {})
        logger.info(f"Executing Sigrok-CLI command: {cmd_name} with params: {params}")

        if cmd_name == "list_devices":
            return self._list_devices()
        elif cmd_name == "acquire_data":
            return self._acquire_data(params)
        elif cmd_name == "analyze_signal":
            return self._analyze_signal(params)
        elif cmd_name == "export_data":
            return self._export_data(params)
        else:
            return self._create_error_response(
                cmd_name, "UNKNOWN_COMMAND", f"Onbekend commando: {cmd_name}"
            )

    def _run_sigrok_cli(self, args: list) -> subprocess.CompletedProcess:
        """Helper to run sigrok-cli command."""
        full_cmd = ["sigrok-cli"] + args
        logger.info(f"Running: {' '.join(full_cmd)}")
        try:
            result = subprocess.run(
                full_cmd, capture_output=True, text=True, check=True
            )
            return result
        except subprocess.CalledProcessError as e:
            logger.error(f"Sigrok-CLI command failed: {e.cmd}, stdout: {e.stdout}, stderr: {e.stderr}")
            raise

    def _list_devices(self) -> dict:
        try:
            result = self._run_sigrok_cli(["--list-devices"])
            devices = []
            # Parse output
            for line in result.stdout.splitlines():
                if "ID:" in line and "-" in line and "(" in line:
                    try:
                        id_part, name_part = line.split('-', 1)
                        device_id = id_part.replace("ID:", "").strip()
                        name = name_part.split('(')[0].strip()
                        devices.append({"id": device_id, "name": name})
                    except (ValueError, IndexError):
                        logger.warning(f"Could not parse device line: {line}")
                        continue
            return self._create_success_response("list_devices", {"devices": devices}, "Apparaten succesvol opgehaald.")
        except subprocess.CalledProcessError as e:
            return self._create_error_response("list_devices", "CLI_ERROR", f"Sigrok-CLI command failed: {e.stderr.strip()}")
        except Exception as e:
            return self._create_error_response("list_devices", "CLI_ERROR", f"An unexpected error occurred: {str(e)}")

    def _acquire_data(self, params: dict) -> dict:
        device_id = params.get("device_id")
        channels = params.get("channels")
        duration_ms = params.get("duration_ms")
        
        if not all([device_id, channels, duration_ms]):
            return self._create_error_response("acquire_data", "MISSING_PARAMETERS", "device_id, channels, and duration_ms zijn vereist.")

        # Example: sigrok-cli --device <device_id> --channels <ch0,ch1> --time <duration_ms> -o captured_data.sr
        output_file = f"captured_data_{device_id}_{duration_ms}ms.sr"
        try:
            self._run_sigrok_cli([
                "--device", device_id,
                "--channels", ",".join(map(str, channels)),
                "--time", str(duration_ms),
                "-o", output_file
            ])
            return self._create_success_response("acquire_data", {"captured_file_path": output_file}, "Data succesvol vastgelegd.")
        except subprocess.CalledProcessError as e:
            return self._create_error_response("acquire_data", "CLI_ERROR", f"Sigrok-CLI command failed: {e.stderr.strip()}")
        except Exception as e:
            return self._create_error_response("acquire_data", "CLI_ERROR", f"An unexpected error occurred: {str(e)}")

    def _analyze_signal(self, params: dict) -> dict:
        input_file = params.get("input_file_path")
        analyzer_name = params.get("analyzer_name")
        analyzer_options = params.get("analyzer_options", {})

        if not all([input_file, analyzer_name]):
            return self._create_error_response("analyze_signal", "MISSING_PARAMETERS", "input_file_path en analyzer_name zijn vereist.")

        args = ["--input-file", input_file, "--analyzer", analyzer_name]
        for key, value in analyzer_options.items():
            args.extend([f"--analyzer-option", f"{key}={value}"])
        
        try:
            result = self._run_sigrok_cli(args)
            # Simplified parsing for example
            decoded_messages = []
            for line in result.stdout.splitlines():
                if "decoded:" in line:
                    decoded_messages.append({"message": line.strip()}) # Placeholder
            return self._create_success_response("analyze_signal", {"protocol": analyzer_name, "decoded_messages": decoded_messages}, "Signaal succesvol geanalyseerd.")
        except subprocess.CalledProcessError as e:
            return self._create_error_response("analyze_signal", "CLI_ERROR", f"Sigrok-CLI command failed: {e.stderr.strip()}")
        except Exception as e:
            return self._create_error_response("analyze_signal", "CLI_ERROR", f"An unexpected error occurred: {str(e)}")

    def _export_data(self, params: dict) -> dict:
        input_file = params.get("input_file_path")
        output_format = params.get("output_format")
        output_file = params.get("output_file_path")

        if not all([input_file, output_format, output_file]):
            return self._create_error_response("export_data", "MISSING_PARAMETERS", "input_file_path, output_format, en output_file_path zijn vereist.")
        
        try:
            self._run_sigrok_cli(["--input-file", input_file, "--output-format", output_format, "-O", output_file])
            return self._create_success_response("export_data", {"exported_file_path": output_file}, "Data succesvol geëxporteerd.")
        except subprocess.CalledProcessError as e:
            return self._create_error_response("export_data", "CLI_ERROR", f"Sigrok-CLI command failed: {e.stderr.strip()}")
        except Exception as e:
            return self._create_error_response("export_data", "CLI_ERROR", f"An unexpected error occurred: {str(e)}")

    def _create_success_response(self, cmd_name: str, data: dict, message: str) -> dict:
        return {
            "status": "success",
            "command_executed": cmd_name,
            "data": data,
            "message": message,
        }

    def _create_error_response(self, cmd_name: str, error_code: str, message: str, details: dict = None) -> dict:
        return {
            "status": "error",
            "command_executed": cmd_name,
            "error_code": error_code,
            "message": message,
            "details": details if details is not None else {},
        }

# Example usage (for testing purposes)
if __name__ == "__main__":
    agent = SigrokCLIAgent()

    # Example: List devices
    # response = agent.execute_command({"command": "list_devices"})
    # print(json.dumps(response, indent=2))

    # Example: Acquire data (requires a connected device)
    # response = agent.execute_command({
    #     "command": "acquire_data",
    #     "parameters": {
    #         "device_id": "demo", # Use 'demo' for testing without real hardware
    #         "channels": [0, 1],
    #         "duration_ms": 100
    #     }
    # })
    # print(json.dumps(response, indent=2))

    # Example: Analyze signal (requires a captured file)
    # response = agent.execute_command({
    #     "command": "analyze_signal",
    #     "parameters": {
    #         "input_file_path": "captured_data_demo_100ms.sr", # Replace with actual file
    #         "analyzer_name": "i2c",
    #         "analyzer_options": {"channel_scl": 0, "channel_sda": 1}
    #     }
    # })
    # print(json.dumps(response, indent=2))
