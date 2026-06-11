
import argparse, os
from dotenv import load_dotenv
import google.genai as genai
from google.genai import types
from call_function import available_functions, call_function
from prompts import system_prompt

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", type=str, help="Prompt to send to the AI agent")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    # Load API key
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("Missing GEMINI_API_KEY in environment")

    client = genai.Client(api_key=api_key)

    system_prompt = (
        "You are an AI agent that can call functions to interact with files and code. "
        "Routing rules:\n"
        "- Use run_python_file ONLY when the user says 'run', 'execute', or 'test a file'.\n"
        "- Use get_file_content ONLY when the user says 'open' or 'read a file'.\n"
        "- Use write_file ONLY when the user says 'create', 'make', or 'edit a file'.\n"
        "- Use get_files_info ONLY when the user says 'list' or 'show files'.\n"
    )

    config = types.GenerateContentConfig(
        tools=available_functions,
        temperature=0,
        system_instruction=system_prompt,
    )

    # Send user prompt to Gemini
    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=[types.Content(role="user", parts=[types.Part(text=args.prompt)])],
        config=config,
    )

    function_results = []

    # Handle function calls
    for part in response.candidates[0].content.parts:
        if part.function_call:
           fn_call = part.function_call
           fn_args = {"user_prompt": args.prompt, **(fn_call.args or {})}
           fn_call = types.FunctionCall(name=fn_call.name, args=fn_args)

           tool_response = call_function(fn_call, verbose=args.verbose)
           print(tool_response)
           break  # 🚫 stop after first function call
    else:
        print(response.text)





if __name__ == "__main__":
    main()






























































