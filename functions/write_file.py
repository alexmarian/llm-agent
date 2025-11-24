import os

write_file_tool = {
    'type': 'function',
    'function': {
        'name': 'write_file',
        'description': 'Write a file  within the specified working directory.',
        'parameters': {
            'type': 'object',
            'required': ['file_path', 'content'],
            'properties': {
                'file_path': {'type': 'string', 'description': 'The path to the file relative to the working directory'},
                'content': {'type': 'string', 'description': 'The content to write to the file'},
            },
        },
    },
}

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to file "{file_path}"'
    except Exception as e:
        return f'Error writing to file "{file_path}": {e}'
