import os
from google.genai import types

def write_file(working_directory, file_path, content):
    wd_path = os.path.abspath(working_directory)
    full_path = os.path.abspath(os.path.join(wd_path, file_path))

    if not full_path.startswith(wd_path):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        if not os.path.exists(full_path):
            with open(full_path, "w") as file:
                file.write(content)
                file.close
        else:
            with open(full_path, "a") as file:
                file.write(content)
                file.close
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="file to write in.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="content to write into the file_path",
            )
        },
    ),
)