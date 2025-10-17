import os
import sys
from dotenv import load_dotenv

from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def get_response(model, contents):
    return client.models.generate_content(model=model, contents=contents)

def main():
    print("running ai")
    if len(sys.argv) < 2:
        print("Please Add Prompt")
        sys.exit(1)
    prompt = sys.argv[1]
    verbose = False
    if len(sys.argv) > 2 and sys.argv[2] == "--verbose":
        verbose = True
    model = "gemini-2.0-flash-001"
    messages = [
            types.Content(role="user", parts=[types.Part(text=prompt)])
        ]
    # res = get_response(model, messages)
    # print(res.text)
    # if verbose:
    #     print(f"User prompt: {prompt}")
    #     print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
    #     print(f"Response tokens: {res.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
