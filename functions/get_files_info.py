import os


def get_files_info(working_directory, directory="."):
    full_path = os.path.abspath(os.path.join(working_directory, directory))

    if not full_path.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(full_path):
        return f'Error: "{directory}" is not a directory'

    try:
        files = []
        for file in os.listdir(full_path):
            path = os.path.join(full_path, file)
            size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            files.append(f"- {file}: file_size={size} bytes, is_dir={is_dir}")

        return "\n".join(files)
    except Exception as e:
        return f"Error listing files: {e}"
