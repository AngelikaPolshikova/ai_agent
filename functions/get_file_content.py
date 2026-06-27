import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try: 
        working_directory_abs = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory_abs, file_path))
        valid_target_dir = os.path.commonpath([working_directory_abs, target_directory]) == working_directory_abs
        
        
        if valid_target_dir !=True :
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(target_directory) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else: 
            with open(target_directory, "r") as f:
                file_content_string = f.read(MAX_CHARS)
                if f.read(1): #confused here
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                            #still confused on last part
        return file_content_string
            
    except Exception as e:
        return f"Error: {e}"
    


from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads file contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type = types.Type.STRING,
                description="File path to read from"
            )
        },
        required=["file_path"]
    ),
)
       
