from os import path
from os import scandir
from google.genai import types

def get_files_info(working_directory, directory="."):
    working_dir_abs = path.abspath(working_directory)
    target_dir = path.normpath(path.join(working_dir_abs, directory))
    valid_target_dir = path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not path.exists(target_dir):
        return f'Error: "{directory}" is not a directory'
    files = []
    with scandir(target_dir) as entries:
        for entry in entries:
            name = entry.name
            stat = entry.stat()
            size = stat.st_size 
            is_dir = entry.is_dir()
            result = f"- {name}: file_size={size} bytes, is_dir={is_dir}"
            files.append(result)
            #print(result)
    return "\n".join(files)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)