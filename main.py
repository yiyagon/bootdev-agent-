import argparse, os
from dotenv import load_dotenv
import google.genai as genai
from google.genai import types
from call_function import available_functions, call_function
from prompts import system_prompt
import time
from google.genai.errors import ServerError, ClientError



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

    # 🔎 Tightened system prompt with explicit steps
    system_prompt = (
        "You are an AI agent that must fix the precedence bug in calculator/pkg/calculator.py. "
        "Steps you MUST follow:\n"
        "1. Call get_files_info to list files.\n"
        "2. Call get_file_content on calculator/pkg/calculator.py.\n"
        "3. Inspect the precedence dictionary. If '+' has precedence 3, this is WRONG.\n"
        "4. Call write_file to change '+' precedence to 1.\n"
        "5. Call run_python_file on calculator/main.py with '3 + 7 * 2'.\n"
        "6. Confirm the result is 17.\n"
        "Do not stop after reading the file. Do not give a final response until you have fixed the bug and verified the correct output."
    )

    config = types.GenerateContentConfig(
        tools=available_functions,
        temperature=0,
        system_instruction=system_prompt,
    )

    # Start conversation history
    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

    # Loop with max 5 iterations (lite version)
    for i in range(5):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",   # ✅ switched model
                contents=messages,
                config=config,
            )
        except ServerError as e:
            if "UNAVAILABLE" in str(e):
                print("Server busy, retrying in 10s...")
                time.sleep(10)
                continue
            else:
                raise
        except ClientError as e:
            print("Client error:", e)
            exit(1)

        # 🔎 Debug prints
        print(f"\n--- Iteration {i+1} ---")
        print("Response text:", response.text)
        for idx, c in enumerate(response.candidates):
            print(f" Candidate {idx}:")
            if c.content and c.content.parts:
                for part in c.content.parts:
                    print("   Part:", part)
            else:
                print("   No content parts in this candidate")

        # Add Gemini’s candidate responses to history
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content:
                    messages.append(candidate.content)

        function_results = []

        # Handle function calls
        for c in response.candidates:
            if not c.content or not c.content.parts:
                continue
            for part in c.content.parts:
                if part.function_call:
                    fn_call = part.function_call
                    fn_args = {"user_prompt": args.prompt, **(fn_call.args or {})}
                    fn_call = types.FunctionCall(name=fn_call.name, args=fn_args)

                    tool_response = call_function(fn_call, verbose=args.verbose)
                    function_results.append(tool_response)
                    print("Tool response:", tool_response)

        # Append tool results to history
        if function_results:
            messages.append(
                types.Content(
                    role="user",
                    parts=[types.Part(text=str(r)) for r in function_results]
                )
            )

        # Check if Gemini produced a final response (no function calls)
        has_function_call = any(
            part.function_call
            for c in response.candidates if c.content and c.content.parts
            for part in c.content.parts
        )

        final_text = response.text.strip() if response.text else ""

        if not has_function_call:
            if final_text:
                print("\nIntermediate response:")
                print(final_text)
            else:
                # ⚡ Stronger reminder injection if Gemini stalls
                print("\nNo content — injecting explicit reminder to call write_file.")
                messages.append(types.Content(
                    role="user",
                    parts=[types.Part(
                        text="You must now call write_file on pkg/calculator.py to change '+' precedence from 3 to 1."
                    )]
                ))

        # 🛑 Throttle: pause between requests to stay under RPM limit
        time.sleep(6)

    print("Lite run finished (5 iterations).")

if __name__ == "__main__":
    main()












































































































