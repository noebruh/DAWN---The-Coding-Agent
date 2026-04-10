import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:

        # making sure AI can't go outside the working_directory
        wd_path = os.path.abspath(working_directory)
        file_path_final = os.path.normpath(os.path.join(wd_path, file_path))
        if os.path.commonpath([wd_path, file_path_final]) != wd_path:
            return f'Error: Cannot write to "{file_path_final}" as it is outside the permitted working directory'
        if os.path.isdir(file_path_final):
            return f'Error: Cannot write to "{file_path_final}" as it is a directory'
        
        # give AI an ability to create directories and files
        os.makedirs(os.path.dirname(file_path_final), exist_ok=True)

        # give AI ability to open up a file and OVERWRITE it
        with open(file_path_final, 'w') as file:
            file.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f'Error: {e}'
    
# Explaining to AI what arguments to pass into this function
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Gives you an ability to create directories and files and to open a file and write into it",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="A path to a file that you want to write into, relative to working directory"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text content to write to the file"
            )
        }
    )
)