import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        # safety checks
        wd_path = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(wd_path, file_path))
        if os.path.commonpath([wd_path, abs_file_path]) != wd_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        # adding args to the command to execute, if user added any
        command = ["python", abs_file_path]
        if args is not None:
            command.extend(args)
        
        # running a subprocess (whatever the fuck that means bru)
        result = subprocess.run(
            command,
            cwd = wd_path,
            capture_output = True,
            text = True,
            timeout = 30
            )
        
        # breaking down what we got as a result of the subprocess running
        result_string = ""
        if result.returncode != 0:
            result_string += f'Process exited with code {result.returncode}'
        if result.stdout == "" and result.stderr == "":
            result_string += "No output produced"
        else:
            if result.stderr != "":
                result_string += f'STDERR: {result.stderr}\n'
            if result.stdout != "":
                result_string += f'STDOUT: {result.stdout}\n'
        return result_string
    
    except Exception as e:
        return f'Error: executing Python file: {e}'


# Explaining to AI what arguments to pass into this function
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs a file that ends in '.py', aka a python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to a python file that you want to execute, relative to working directory."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="A list of optional arguments to specify when running a python file."
            ),
        },
    ),
)