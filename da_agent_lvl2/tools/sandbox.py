import ast
import subprocess
import uuid
from pathlib import Path

TEMP_DIR = Path("temp")
TEMP_DIR.mkdir(exist_ok=True)

OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

FORBIDDEN_IMPORTS = {
    "os",
    "sys",
    "subprocess",
    "socket",
    "shutil",
    "requests",
    "urllib"
}

FORBIDDEN_FUNCTIONS = {
    "eval",
    "exec",
    "__import__"
}


def validate_code(code):

    try:

        tree = ast.parse(code)

        for node in ast.walk(tree):

            # Detect forbidden imports
            if isinstance(node, ast.Import):

                for alias in node.names:

                    if alias.name.split(".")[0] in FORBIDDEN_IMPORTS:

                        return False, f"Forbidden import: {alias.name}"

            # Detect forbidden from-imports
            elif isinstance(node, ast.ImportFrom):

                if node.module:

                    if node.module.split(".")[0] in FORBIDDEN_IMPORTS:

                        return False, f"Forbidden import: {node.module}"

            # Detect forbidden function calls
            elif isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):

                    if node.func.id in FORBIDDEN_FUNCTIONS:

                        return False, f"Forbidden function: {node.func.id}"

        return True, ""

    except Exception as e:

        return False, str(e)


def run_code(code):

    # Validate generated code before execution
    is_valid, validation_error = validate_code(code)

    if not is_valid:

        return {
            "success": False,
            "stdout": "",
            "stderr": validation_error,
            "warnings": ""
        }

    # Create temporary execution script
    job_id = str(uuid.uuid4())

    script_path = TEMP_DIR / f"{job_id}.py"

    with open(script_path, "w") as f:
        f.write(code)

    # Docker sandbox command
    command = [
            "docker",
            "run",
            "--rm",

            "--network", "none",

            "--memory", "512m",

            "--cpus", "1",

            "--pids-limit", "64",

            "--read-only",

            "-e", "MPLCONFIGDIR=/tmp/matplotlib",

            "-v",
            f"{Path.cwd()}/data:/workspace/data:ro",

            "-v",
            f"{Path.cwd()}/outputs:/workspace/outputs",

            "-v",
            f"{Path.cwd()}/temp:/workspace/temp",

            "-v",
            f"{Path.cwd()}/temp:/tmp",

            "-w",
            "/workspace",

            "ai-sandbox",

            "python",
            "-W",
            "ignore",

            f"/workspace/{script_path}"
        ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        stderr = result.stderr.strip()

        # Separate warnings from real errors
        warning_lines = []
        error_lines = []

        for line in stderr.splitlines():

            if (
                "Warning" in line
                or "FutureWarning" in line
                or "UserWarning" in line
            ):
                warning_lines.append(line)

            else:
                error_lines.append(line)

        warnings = "\n".join(warning_lines)
        real_errors = "\n".join(error_lines)

        # Determine true execution success
        success = (
            result.returncode == 0
            and "Traceback" not in real_errors
            and "SyntaxError" not in real_errors
            and "KeyError" not in real_errors
            and "Exception" not in real_errors
        )

        return {
            "success": success,
            "stdout": result.stdout,
            "stderr": real_errors,
            "warnings": warnings
        }

    except subprocess.TimeoutExpired:

        return {
            "success": False,
            "stdout": "",
            "stderr": "Execution timed out",
            "warnings": ""
        }