import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    abs_working_directory = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(abs_working_directory, file_path))

    if not target_file.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        commands = ["uv", "run", target_file]
        if args:
            commands.extend(args)
        completed_process = subprocess.run(
            commands,
            capture_output=True,
            text=True,
            cwd=abs_working_directory,
            timeout=30
                    )
        stdout = completed_process.stdout
        stderr = completed_process.stderr
        if len(stdout) <= 0 and len(stderr) <= 0:
            return "No output produced"
        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"
        return f"STDOUT:\n{completed_process.stdout}\nSTDERR:\n{completed_process.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
