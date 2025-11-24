import os
from .config import MAX_CHARS

get_file_content_tool = {
    'type': 'function',
    'function': {
        'name': 'get_file_content',
        'description': 'Get the content of a file within the specified working directory.',
        'parameters': {
            'type': 'object',
            'required': ['file_path'],
            'properties': {
                'file_path': {'type': 'string', 'description': 'The path to the file relative to the working directory'},
            },
        },
    },
}

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(abs_file_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(abs_file_path, "r") as f:
            content = f.read(MAX_CHARS)
            if os.path.getsize(abs_file_path) > MAX_CHARS:
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
        return content
    except Exception as e:
        return f'Error reading file "{file_path}": {e}'
