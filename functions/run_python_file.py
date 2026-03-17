import os
import subprocess

def run_python_file(working_directory: str, filepath: str, args=[]):
    abs_working_dir = os.path.abspath(working_directory)

    abs_file_path = os.path.abspath(os.path.join(working_directory, filepath))

    if not abs_file_path.startswith(abs_working_dir):
        return f'Error: "{filepath}" is not in the working directory'

    if not os.path.isfile(abs_file_path):
        return f'Error: {filepath} is not a file'
    
    if not filepath.endswith(".py"):
        return f'Error: {filepath} is not a python file'
    
    try:
        final_args = ["python3", filepath]
        final_args.extend(args)
        output = subprocess.run(
            final_args, 
            cwd=abs_working_dir, 
            timeout=30, 
            capture_output=True
        )
        final_string =  f"""
            STDOUT: {output.stdout}
            STDERR: {output.stderr}
        """
        if output.stdout == "" and output.stderr == "":
            final_string = "No output produced\n"
        if output.returncode != 0:
            final_string += f"Process exited with code: {output.returncode}"
        return final_string
    except Exception as e:
        return f'Error: executing python file {e}'


schema_run_python_file = {
    "name": "run_python_file",
    "description": "Runs a python file with python3 interpreter. Accepts additional cli arguments as an optional array",
    "parameters": {
        "type": "object",
        "properties": {
            "filepath": {
                "type": "string",
                "description": "The file to run, relative to the working directory"
            },
            "args": {
                "type": "list[string]",
                "description": "An optional list of strings to be used as the CLI args for the python file"
            }
        },
        "required": ['filepath']  # optional since Gemini didn't enforce it
    }
}

