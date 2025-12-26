import os
from google import genai
from functions.config import MAX_CHARS   

def get_file_content(working_file_path, file_path):
    try:    
        abs_working = os.path.abspath(working_file_path)

        # joining the abs working 
        abs_target_file = os.path.normpath(os.path.join(abs_working, file_path))

        # if outside the working file_path, returna string error
        if not abs_target_file.startswith(abs_working):
            return (f'Error: Cannot list "{file_path}" as it is outside the permitted working directory.')
        
        if not os.path.isfile(abs_target_file):
            return (f'Error: File not found or is not a regular file: "{file_path}"')

        with open(abs_target_file, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            
            if len(file_content_string) > MAX_CHARS:
                file_content_string = f'"{file_content_string[:MAX_CHARS]}"...File "{file_path}" truncated at 10000 characters'

        return file_content_string
    except Exception as e:
       return (f"Error eccored: {e}")
       


schema_get_file_content = genai.types.FunctionDeclaration(
    name="get_file_content",
    description="Gets file content of the files constrained to the working file_path.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The file_path to extract content from, relative to the working file_path.",
            ),
        },
    ),
)

