import os
from google.genai import types

# working_directory is the name of the directory that the agent can operate inside
# directory is the name of the directory the agent wants to access. 
# Gotta make sure it can't go outside working_directory
def get_files_info(working_directory, directory="."):
    try:
        
        wd_absolute_path = os.path.abspath(working_directory)   # get absolute path of the working_directory
        target_dir = os.path.normpath(os.path.join(wd_absolute_path, directory))    # get absolute path of whatever agent wants to access inside working_directory
        valid_target_dir = os.path.commonpath([wd_absolute_path, target_dir]) == wd_absolute_path   # checking if what agents wants to access is inside working_directory
        if (not valid_target_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        # getting info about what's inside the directory that agent wants to access
        # and returning a single string with allat info I guess for agent to precoess because it deosnt give af about lists it understands just plain text and strings
        dir_list = os.listdir(target_dir)
        final_list = []
        string = ""
        for obj_name in dir_list:
            obj_path = os.path.join(target_dir, obj_name)
            string = f"- {obj_name}: file_size={os.path.getsize(obj_path)} bytes, is_dir={os.path.isdir(obj_path)}"
            final_list.append(string)
        return "\n".join(final_list)
    
    except Exception as e:
        return f"Error: {e}"

# Explaining to AI what arguments to pass into this function
schema_get_files_info = types.FunctionDeclaration(
name="get_files_info",
description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "directory": types.Schema(
             type=types.Type.STRING,
             description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)