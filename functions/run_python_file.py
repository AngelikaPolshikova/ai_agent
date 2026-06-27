import os, subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try: 
        working_directory_abs = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_dir = os.path.commonpath([working_directory_abs, target_directory]) == working_directory_abs
        
        
        if valid_target_dir !=True :
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_directory) == False: #target_dir or file_path inside os.isfile?
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if target_directory.endswith('.py') != True:
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_directory]
        output =[]
        if args != None:
            command.extend(args)
        subprosess_result = subprocess.run(command,cwd= working_directory_abs, capture_output=True, text=True, timeout =30)
        
        if subprosess_result.returncode !=0:
            output.append(f"Process exited with code {subprosess_result.returncode}")
    
        if not subprosess_result.stdout and not subprosess_result.stderr: #if both stdout & stderr contain no output (both attributed of Completed Process)
            output.append("No output produced")
        if subprosess_result.stdout: 
            output.append(f"STDOUT: \n{subprosess_result.stdout}")
        if subprosess_result.stderr: 
            output.append(f"STDERR: \n{subprosess_result.stderr}") 
        
        return "\n".join(output)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to run",
            ),
            "args": types.Schema(
                type = types.Type.ARRAY,
                items = types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional arguments to pass when executing the script"
            )
        },
        required=["file_path"]
    ),
)
