import os
from config import MAX_CHARACTERS_FROM_A_FILE
from google.genai import types

def get_file_content(working_directory, file_path):
    try:

        # we made sure the file the agent wants to access is inside the working_directory that we allow it to access
        wd_abspath = os.path.abspath(working_directory)
        filepath_abspath = os.path.normpath(os.path.join(wd_abspath, file_path))
        if os.path.commonpath([wd_abspath, filepath_abspath]) != wd_abspath:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(filepath_abspath):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        # Read the file and return its contents as a string
        with open(filepath_abspath, 'r') as file:
            file_contents = file.read(MAX_CHARACTERS_FROM_A_FILE)
            if file.read(1):
                file_contents += f'[...File "{file_path}" truncated at {MAX_CHARACTERS_FROM_A_FILE} characters]'
            return file_contents
        
    except Exception as e:
        return f"Error: {e}"

# Explaining to AI what arguments to pass into this function
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="tells you what is inside of a file. It works specifically for file contents, not directory contents.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING, 
                description="A path to a file that you want to see contents of, relative to the working directory"
            )
        }
    )
)
