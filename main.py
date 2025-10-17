import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def get_response(model, contents):
    return client.models.generate_content(model=model, contents=contents)

def main():
    res = get_response("gemini-2.0-flash-001", "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    print(res.text)
    print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {res.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
