from google import genai

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call, verbose=False):
    functions = {
        'get_files_info': get_files_info,
        'get_file_content': get_file_content,
        'run_python_file': run_python_file,
		'write_file': write_file
    }
    # function_call is the types.functioncall object with name and args
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_name = function_call.name
    
    try:
        # run python file by giving it working dir, filepath and args
        function_result = functions[function_name]('./calculator', **function_call.args) 
        return genai.types.Content(
        role="tool",
        parts=[
            genai.types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            
            )
        ],
        )
    except SyntaxError as e:
        # invalid func error is syntax error
        return genai.types.Content(
        role="tool",
        parts=[
            genai.types.Part.from_function_response(
            name=function_name,
            response={"error": f"Unknown function: {function_name}"},
            )
        ],
        )