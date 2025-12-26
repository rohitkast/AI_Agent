import os
from google import genai

def get_files_info(working_directory, directory='.'):
   try:  
        # get abs path of working dir. 
        abs_working = os.path.abspath(working_directory)

        # joining the abs working 
        target_path = os.path.normpath(os.path.join(abs_working, directory))
        
        # if outside the working directory, returna string error
        if not os.path.commonpath([abs_working, target_path]) == abs_working:
            return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        
        # if directory is not a directory return errror string
        if not os.path.isdir(target_path):
            return (f'Error: "{directory}" is not a directory')

        directory = 'current' if directory == '.' else directory
        details = f"Result for {directory} directory: \n"
        
        # return details of the directory - name: size, is_dir
        for item in os.listdir(target_path):
            item_path = os.path.join(target_path, item)

            details += f"-{item}: file_size={os.path.getsize(item_path)} is_dir={os.path.isdir(item_path)}\n"
        return details
   except Exception as e:
        # catch directory search errors and return Error: 
       return (f"Error eccored: {e}")
       
schema_get_files_info = genai.types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "directory": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)