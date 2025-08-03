import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import MODEL_NAME, SYSTEM_PROMPT
from functions.call_function import call_function
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file


def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <prompt>")
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    available_functions = types.Tool(
        function_declarations=[
            schema_get_files_info,
            schema_get_file_content,
            schema_run_python_file,
            schema_write_file,
        ]
    )

    prompt = sys.argv[1]
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    res = client.models.generate_content(
        model=MODEL_NAME,
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT, tools=[available_functions]
        ),
    )

    if verbose:
        print("User prompt: ", prompt)
        print("Prompt tokens:", {res.usage_metadata.prompt_token_count})
        print("Response tokens:", {res.usage_metadata.candidates_token_count})
    if res.function_calls:
        for function_call in res.function_calls:
            function_call_result = call_function(function_call, verbose=verbose)
            if (
                not function_call_result.parts
                or not function_call_result.parts[0].function_response.response
            ):
                raise Exception(f"Error when calling {function_call.name}")
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(res.text)


if __name__ == "__main__":
    main()
