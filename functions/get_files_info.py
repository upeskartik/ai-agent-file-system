import os

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)

    abs_directory = os.path.abspath(os.path.join(working_directory, directory))

    if not abs_directory.startswith(abs_working_dir):
        return f'Error: "{directory}" is not in the working directory'
    
    contents = os.listdir(abs_directory)
    final_response = ""
    for content in contents:
        content_path = os.path.join(abs_directory, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"
    return final_response

schema_get_files_info = {
    "name": "get_files_info",
    "description": "Lists files and directories. Use ONLY when user asks to explore or list folders.",
    "parameters": {
        "type": "object",
        "properties": {
            "directory": {
                "type": "string",
                "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)"
            }
        },
        "required": []  # optional since Gemini didn't enforce it
    }
}