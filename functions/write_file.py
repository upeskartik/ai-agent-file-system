import os

def write_file(working_directory, filepath, content):
    abs_working_dir = os.path.abspath(working_directory)

    abs_file_path = os.path.abspath(os.path.join(working_directory, filepath))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{filepath}" is not in the working directory'
    parent_dir = os.path.dirname(abs_file_path)
    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except Exception as e:
            return f'Could not create the parent dir: {parent_dir} = {e}'
    if not os.path.isfile(abs_file_path):
        pass
    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{filepath}" ({len(content)} characters written)'
    except Exception as e:
        return f'Failed to write to "{filepath}, {e}'


schema_write_file = {
    "name": "write_file",
    "description": "Write or overwrite content in a file. Use this when user asks to write, create, or update a file. Overwrites an existing file or writes to a new file if it doesn't exist (and creates required parent dirs safely), constrined to the working directory ",
    "parameters": {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "The path of the file to write"
            },
            "content": {
                "type": "string",
                "description": "The contents to write to a file as a string"
            }
        },
        "required": ['filepath', 'content']  # optional since Gemini didn't enforce it
    }
}