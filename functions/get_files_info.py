import os



def get_files_info(working_directory: str, directory: str = ".") -> str:
    try: 
        working_directory_abs = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(working_directory_abs, directory))
        valid_target_dir = os.path.commonpath([working_directory_abs, target_directory]) == working_directory_abs
        
        

        if valid_target_dir is False:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'  
        if os.path.isdir(target_directory) != True: 
            return f'Error: "{directory}" is not a directory'
        else:
            names = os.listdir(target_directory) 
            items =[]
            for name in names: #name, file size, if dir
                
                full_path = os.path.join(target_directory, name)
                size = os.path.getsize(full_path)
                is_dir = os.path.isdir(full_path)

                items.append(f"- {name}: file_size={size} bytes, is_dir={is_dir}")
                # items.append( size)
                # items.append(is_dir)
            return "\n".join(items)


                



            
    except Exception as e:
        return f"Error: {e}"
    

from google.genai import types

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