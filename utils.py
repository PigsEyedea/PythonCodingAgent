from google.genai import types

from functions.function_schemas import *
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file],
)

llm_config=types.GenerateContentConfig(system_instruction=system_prompt,
            tools=[available_functions],
            temperature=0)


def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
    
    function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file
    }

    function_name = function_call.name or ""

    if function_name not in function_map.keys():
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"}
                )
            ]
        )

    args = dict(function_call.args) if function_call.args else {}

    args["working_directory"] = "./calculator"

    function_result=function_map[function_name](**args)
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
            name=function_name,
            response={"result": function_result},
            )
        ]   
    )

def get_response_obj(prompt,client,mod="gemini-2.5-flash"):

    response = client.models.generate_content(
        model = mod, 
        contents = prompt,
        config = llm_config
    )
    
    if response is None:
        raise RuntimeError("Whoops... the request to the gemini api failed so the whole program is crashing now")
    return response



def verbose_report(user_prompt,response_obj):
    prompt_tokens=response_obj.usage_metadata.prompt_token_count
    response_tokens=response_obj.usage_metadata.candidates_token_count
    inputline=f"User prompt: {user_prompt}"
    inputtokenline=f"Prompt tokens: {prompt_tokens}"
    responsetokenline=f"Response tokens: {response_tokens}"
    return inputline+"\n"+inputtokenline+"\n"+responsetokenline
