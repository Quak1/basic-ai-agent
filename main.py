import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types


def main():
    load_dotenv()

    verbose = "--verbose" in sys.argv
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <prompt>")
        sys.exit(1)

    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    prompt = sys.argv[1]
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)])]
    res = client.models.generate_content(model="gemini-2.0-flash", contents=messages)

    if verbose:
        print("User prompt: ", prompt)
        print("Prompt tokens:", {res.usage_metadata.prompt_token_count})
        print("Response tokens:", {res.usage_metadata.candidates_token_count})
    print(res.text)


if __name__ == "__main__":
    main()
