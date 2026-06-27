import os 

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try: 
        working_directory_abs = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_dir = os.path.commonpath([working_directory_abs, target_directory]) == working_directory_abs
        
        

        if valid_target_dir is False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'  
        if os.path.isdir(target_directory) == True:  
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            os.makedirs(os.path.dirname(target_directory), exist_ok =True)
            with open(target_directory, "w") as f:
                f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'


            
    except Exception as e:
        return f"Error: {e}"
        

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The name of the file to write",
            ),
            "content": types.Schema(
                type = types.Type.STRING,
                description="The text content to write into the file"
            )
        },
        required=["file_path", "content"]
    ),
)
