import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_file_path = (
            os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        )
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file]
        if args:
            command.extend(args)
        process = subprocess.run(
            command,
            timeout=30,
            capture_output=True,
            text=True,
            cwd=working_dir_abs,
        )
        result = ""
        if process.returncode != 0:
            result += f"Process exited with code {process.returncode}"
        if not process.stdout and not process.stderr:
            result += "\nNo output produced"
        if process.stdout:
            result += f"\nSTDOUT: {process.stdout}"
        if process.stderr:
            result += f"\nSTDERR: {process.stderr}"
        return result
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes (runs) python file at a specified file path relative to the working directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to execute, relative to the working directory",
                },
                "args": {
                    "type": "array",
                    "description": "Content to write",
                    "items": {"type": "string"},
                },
            },
        },
    },
}
