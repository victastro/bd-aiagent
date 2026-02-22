import subprocess
from os import path, makedirs

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = path.abspath(working_directory)
        target_path = path.normpath(path.join(working_dir_abs, file_path))
        valid_target = path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        _,ext = path.splitext(target_path)
        if ext != '.py':
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args != None:
            command.extend(args)
        completed = subprocess.run(command, cwd=working_directory, capture_output=True, timeout=30, text=True)
        result = ""
        if completed.returncode != 0:
            result = f"Process exited with code {completed.returncode}\n"
        output = ""
        if completed.stdout:
            output = f"STDOUT:{completed.stdout}\n"
        if completed.stderr:
            output = f"{output}STDERR:{completed.stderr}\n"
        if len(output) == 0:
            output = "No output produced"
        return f"{result}{output}"
    except Exception as e:
        return f"Error: executing Python file: {e}"