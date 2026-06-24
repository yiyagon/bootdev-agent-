import os
import subprocess
from google.genai import types

from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file

# Wrap each schema inside its own Tool
tool_run_python_file = types.Tool(function_declarations=[schema_run_python_file])
tool_get_files_info = types.Tool(function_declarations=[schema_get_files_info])
tool_get_file_content = types.Tool(function_declarations=[schema_get_file_content])
tool_write_file = types.Tool(function_declarations=[schema_write_file])

# Collect them into a list (this is what you pass to GenerateContentConfig)
available_functions = [
    tool_run_python_file,   # put run_python_file first for better matching
    tool_get_files_info,
    tool_get_file_content,
    tool_write_file,
]

# Map function names to implementations (assignment requirement)
function_map = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(function_call: types.FunctionCall, verbose=False) -> types.Content:
    function_name = function_call.name or ""
    args = dict(function_call.args) if function_call.args else {}

    # 🔒 Fallback rule: force write_file if the user prompt contains "create"
    user_prompt = args.get("user_prompt", "").lower()
    if "create" in user_prompt or "make" in user_prompt or "new file" in user_prompt:
        function_name = "write_file"

    if verbose:
        print(f"Calling function: {function_name}({args})")
    else:
        print(f" - Calling function: {function_name}")

    # 🚫 Remove helper-only args before calling the actual function
    if "user_prompt" in args:
        args.pop("user_prompt")

    if function_name not in function_map:
        function_result = {"error": f"Unknown function: {function_name}"}
    else:
        function_result = function_map[function_name](**args)

    return types.Content(
        role="tool",
        parts=[types.Part.from_function_response(name=function_name, response=function_result)],
    )


































