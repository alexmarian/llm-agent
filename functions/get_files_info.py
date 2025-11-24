import os
MAX_CHARS = 10000

get_files_info_tool = {
    'type': 'function',
    'function': {
        'name': 'get_files_info',
        'description': 'Get information about files in a directory within the specified working directory.',
        'parameters': {
            'type': 'object',
            'required': [ 'directory'],
            'properties': {
                'directory': {'type': 'string', 'description': 'The directory path relative to the working directory (default is current directory)'},
            },
        },
    },
}

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    if not target_dir.startswith(abs_working_dir):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    try:
        files_info = []
        for filename in os.listdir(target_dir):
            filepath = os.path.join(target_dir, filename)
            file_size = 0
            is_dir = os.path.isdir(filepath)
            file_size = os.path.getsize(filepath)
            files_info.append(
                f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        return "\n".join(files_info)
    except Exception as e:
        return f"Error listing files: {e}"