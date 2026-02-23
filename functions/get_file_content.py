from os import path
from config import FILE_MAX_CHARS
from google.genai import types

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
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Gets the content of a file by path relative to the working directory. The content is limited to at most {FILE_MAX_CHARS} characters, and if that limit is reach a message about it being truncated will be added.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path of the file to get content from, relative to the working directory",
            ),
        },
        required=["file_path"]        
    ),
)