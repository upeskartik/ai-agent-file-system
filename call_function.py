from functions.get_file_content import get_files_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file
import json

working_directory = "calculator"
def call_function(function_call_part, verbose=False):
    global working_directory
    if verbose:
        print(f'Calling function: {function_call_part["name"]}({function_call_part["args"]})')
    else:
        print(f'Calling function: {function_call_part["name"]}')
    
    if working_directory in function_call_part["args"]["filepath"]:
        working_directory = "."
    result = ""
    if function_call_part["name"] == "get_files_info":
        result = get_files_info(working_directory, **function_call_part["args"])
    if function_call_part["name"] == "get_files_content":
        result = get_files_content(working_directory, **function_call_part["args"])
    if function_call_part["name"] == "run_python_file":
        result = run_python_file(working_directory, **function_call_part["args"])
    if function_call_part["name"] == "write_file":
        result = write_file(working_directory, **function_call_part["args"])
    if result == "":
        return {
                    "role": "assistant",
                    "content": f"""
            Tool execution result:

            Tool: {function_call_part["name"]}

            Result:
            {"error": f'Unknown Function {function_call_part["name"]}'}

            Now continue solving the task.
            If the task is complete given by the user, give final answer.
            Otherwise, call next tool.
            """
        }  
        # {
        #     "role": "assistant",
        #     "content": json.dumps({
        #         "tool_name": function_call_part["name"],
        #         "tool_result": {"error": f'Unknown Function {function_call_part["name"]}'}
        #     })
        # }
    return {
                "role": "assistant",
                "content": f"""
        Tool execution result:

        Tool: {function_call_part["name"]}

        Result:
        {result}

        continue solving the task given by the user role
        If the task is not complete given by the user, think of the other tool that can be used
        If the task is complete given by the user, give final answer.
        """
    } 
    # {
    #         "role": "assistant",
    #         "content": json.dumps({
    #             "tool_name": function_call_part["name"],
    #             "tool_result": result
    #         })
    #     }

