from os import path
from config import FILE_MAX_CHARS

def get_file_content(working_directory, file_path):
    working_dir_abs = path.abspath(working_directory)
    target_path = path.normpath(path.join(working_dir_abs, file_path))
    valid_target = path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_target:
        return f'Error: Cannot read "{target_path}" as it is outside the permitted working directory'
    if not path.exists(target_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(target_path, 'r') as file:
            content = file.read(FILE_MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {FILE_MAX_CHARS} characters]'
        return content
    except:
        return f'Error: Failed to read contents of: "{file_path}"'