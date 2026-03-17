import os

from config import MAX_CHARS
def get_files_content(working_directory, filepath):
    abs_working_dir = os.path.abspath(working_directory)

    abs_file_path = os.path.abspath(os.path.join(working_directory, filepath))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{filepath}" is not in the working directory'
    print("abs file path: ", filepath)
    if not os.path.isfile(abs_file_path):
        return f'Error: "{filepath}" is not a file'
    
    try:
        print(abs_file_path)
        with open(abs_file_path, "r") as r:
            file_content_string = r.read(MAX_CHARS)
            if len(file_content_string) >= MAX_CHARS:
                file_content_string += (
                    f'[...File "{filepath}" truncated at 1000 characters]'
                )
        return file_content_string
    except Exception as e:
        return f'Exception reading file {e}'

schema_get_files_content = {
    "name": "get_files_content",
    "description": "Reads and returns the content of a specific file. Use this when the user asks what is inside a file.",
    "parameters": {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "The path to the file, from the worling directory"
            }
        },
        "required": ['filepath']  # optional since Gemini didn't enforce it
    }
}