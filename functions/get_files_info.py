import os


def get_files_info(working_directory: str, directory: str = ".") -> str:

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        child_infos = (
            get_path_info(target_dir, path) for path in os.listdir(target_dir)
        )
        return "\n".join(child_infos)
    except Exception as e:
        return f"Error: {e}"


def get_path_info(target_dir: str, path: str) -> str:
    full_path = os.path.normpath(os.path.join(target_dir, path))
    return f"- {path}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
