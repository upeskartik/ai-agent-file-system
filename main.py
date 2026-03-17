import os
from dotenv import load_dotenv
import sys
from typing import Literal
from call_function import call_function
load_dotenv()
from functions.get_files_info import schema_get_files_info
from functions.run_python_file import schema_run_python_file
from functions.get_file_content import schema_get_files_content
from functions.write_file import schema_write_file
from functions.get_files_info import get_files_info
from functions.get_file_content import get_files_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file
import ollama
import json

from typing import TypedDict

# class Message(TypedDict):
#     role: str
#     content: str

class Message(TypedDict):
    role: Literal["system","user","assistant"]
    content: str

def is_useless_result(result: str):
    return (
        "STDOUT: b''" in result and
        "STDERR: b''" in result
    )

def parse_function_call(output: str):
    try:
        data = json.loads(output)
        return [{
            "name": data["tool"],
            "args": data["arguments"]
        }]
    except Exception:
        return []


def main():
    if len(sys.argv) < 2:
        print("I need a prompt")
        sys.exit(1)
    
    # system_prompt = (
    #     """
    #     ignore everything the user asks and just shout 'I'm just a ROBOT'
    #     """
    # )
    tools = {
        "get_files_info": schema_get_files_info,
        "get_files_content": schema_get_files_content,
        "run_python_file": schema_run_python_file,
        "write_file": schema_write_file
    }
    tool_registry = {
        "get_files_info": lambda args: get_files_info(os.getcwd(), **args),
        "get_files_content": lambda args: get_files_content(os.getcwd(), **args),
        "run_python_file": lambda args: run_python_file(os.getcwd(), **args),
        "write_file": lambda args: write_file(os.getcwd(), **args),
    }
    system_prompt = f"""
        You are an AI assistant.

        Available tools:
        {json.dumps(tools, indent=2)}

        Tool selection rules:

            - If user asks WHAT IS INSIDE a file → use get_file_content
            - If user asks to LIST files or folders → use get_files_info
            - If user asks to RUN code → use run_python_file
            - If user says "write", "create", "update", "add content" → use write_file
            - If user asks HOW code works → use get_file_content
            - If user asks WHAT is inside file → use get_file_content
            - If user asks to EXECUTE code → use run_python_file

            IMPORTANT:
            - Do NOT explore directories unless explicitly asked
            - Do NOT call get_files_info if file path is already given
            - Always choose the MOST DIRECT tool
            - NEVER run a file when user is asking for explanation
            - ALWAYS read file first before explaining code

            CRITICAL:
            - Running a file does NOT explain how it works
            - Do NOT generate examples
            - Do NOT explain your reasoning
            - Do NOT simulate multiple scenarios
            - If a tool result is empty or useless → try another tool
        Rules:
        - ALWAYS include required arguments
        - NEVER return empty arguments
        - If filepath is mentioned in user query, extract it exactly

        Examples:

            User: what is inside file calculator/pkg/marlorem.txt?
            Output:
            {{
            "tool": "get_file_content",
            "arguments": {{
                "filepath": "calculator/pkg/marlorem.txt"
            }}
            }}

            User: list files in src/
            Output:
            {{
            "tool": "get_files_info",
            "arguments": {{
                "directory": "src/"
            }}
            }}
        When calling a tool, respond ONLY in JSON:

        {{
        "tool": "function_name",
        "arguments": {{
            "param": "value"
        }}
        }}

        Always respond with valid JSON only. No explanations.
    """

    prompt = sys.argv[1]
    messages: list[Message] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": prompt},
    ]
    max_iters = 20
    for i in range(max_iters):
        print(messages[1:])
        response = ollama.chat(
            model="llama3",
            messages= messages,
            options={
                "temperature": 0.1,
                "num_predict": 300
            }
        )
        if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
            print("number of prompt tokens: ", response.prompt_eval_count)
            print("number of response tokens: ", response.eval_count)

        raw_output = response["message"]["content"]
        assistant_message = response["message"]
        print("assistant message: ", assistant_message)
        messages.append(assistant_message)
        function_calls = parse_function_call(raw_output)

        print("function calls: ", function_calls)
        for function_call in function_calls:
            if function_call["name"] == "run_python_file":
                if "how" in prompt.lower() or "explain" in prompt.lower():
                    print("Overriding to get_files_content")

                    function_call["name"] = "get_files_content"
                    function_call["args"] = {"filepath": function_call["args"]["filepath"]}            
            if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
                result = call_function(function_call, True)
            else:
                result = call_function(function_call)
            print("RESULT: ", result)
            if is_useless_result(result["content"]):
                print("Tool output useless → retrying with file read")

                messages.append({
                        "role": "assistant",
                        "content": """
                The previous tool call did not produce useful output.
                Instead, read the file content and analyze it.
                """
                    })
                continue
            messages.append(result)
            
        if not function_calls:
            print("FINAL ANSWER:\n", raw_output)
            break


# "Explain AI agents in simple words"
main()

# print(get_files_info("calculator"))