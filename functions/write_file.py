import os

def write_file(working_directory, file_path, content):
    try:    
        abs_working = os.path.abspath(working_directory)

        # joining the abs working 
        abs_target_file = os.path.normpath(os.path.join(abs_working, file_path))

        # if outside the working directory, returna string error
        if not abs_target_file.startswith(abs_working):
            return (f'Error: Cannot list "{file_path}" as it is outside the permitted working directory')
        

            
        with open(abs_target_file, "w") as f:
            f.write(content)
            
        return (f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
       return (f"Error eccored: {e}")


from google import genai

schema_write_file = genai.types.FunctionDeclaration(
    name="write_file",
    description="Overwrites the file_path provided in arguments with the content, which also is provided. The file path is contrained to working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The file_path is the file to overwrite, relative to the working directory. It is needed for the funtion to work. ",
            ),
            
            "content": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The content that is to be written in the file_path provided. It is a compulsory argument needed."
            ),
            
      },
    ),
)