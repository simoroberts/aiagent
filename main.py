import os
import sys
from dotenv import load_dotenv

from google import genai
from google.genai import types

from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.schemas import schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file
from functions.write_file import write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_write_file,
        schema_run_python_file,
    ]
)

def get_response(model, contents, config):
    return client.models.generate_content(
            model=model,
            contents=contents,
            config=config
    )

callables = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
}

def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = function_call_part.args
    func = callables.get(function_name, None)
    if not func:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    function_args["working_directory"] = "./calculator"
    function_result = func(**function_args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )

def main():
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
    system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

    config = types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )

    res = get_response(model, messages, config)
    if res.function_calls :
        for function_call_part in res.function_calls:
            if verbose:
                print(f"Calling function: {function_call_part.name}({function_call_part.args})")
            else:
                print(f" - Calling function: {function_call_part.name}")

            function_call_result = call_function(function_call_part, False)
            if not function_call_result.parts[0].function_response.response:
                raise Exception("Missing Response")
            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    else:
        print(res.text)
    if verbose:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {res.usage_metadata.candidates_token_count}")


if __name__ == "__main__":
    main()
