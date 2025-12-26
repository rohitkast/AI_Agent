import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    try:    
        abs_working = os.path.abspath(working_directory)
        # joining the abs working 
        abs_target_file = os.path.normpath(os.path.join(abs_working, file_path))

        # if outside the working directory, returna string error
        if not abs_target_file.startswith(abs_working):
            return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')
        
        if not os.path.exists(abs_target_file):
            return (f'Error: File "{file_path}" not found.')

        if not file_path.endswith(".py"):
            return(f'Error: "{file_path}" is not a Python file.')
        #  print("hahah")

        completed = subprocess.run(["python", abs_target_file] + args, timeout=30000, capture_output=True,)
        # print(completed.stdout)
        returnCode = completed.returncode

        if completed.stdout == None:
            return("No output produced")
        
        if not returnCode == 0:
            return(f"STDOUT: {completed.stdout}\nSTDERR: {completed.stderr}\nProcess exited with code {returnCode}")
         
        return(f"STDOUT: {completed.stdout}\nSTDERR: {completed.stderr}")
    except Exception as e:
       return (f"Error: executing Python file: {e}")

from google import genai

schema_run_python_file = genai.types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the function mentioned in the parameter as the file_path, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "file_path": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The file_path is the file to run, relative to the working directory. It is needed for the funtion to work. ",
            ),
      },
    ),
)