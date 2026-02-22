from os import path, makedirs

def write_file(working_directory, file_path, content):
    working_dir_abs = path.abspath(working_directory)
    target_path = path.normpath(path.join(working_dir_abs, file_path))
    valid_target = path.commonpath([working_dir_abs, target_path]) == working_dir_abs
    if not valid_target:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if path.isdir(target_path):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        makedirs(path.dirname(target_path), exist_ok=True)
        with open(target_path, mode='w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except:
        return f'Error: Failed to write to file "{file_path}"'