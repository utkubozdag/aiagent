import os
from google.genai import types

MAX_CHARS = 10000

def get_file_content(working_directory, file_path):
    wd_path = os.path.abspath(working_directory)
    full_path = os.path.join(wd_path, file_path)

    if not os.path.commonpath([wd_path]) == os.path.commonpath([wd_path, full_path]):
       return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_path):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    

    try:
        with open(full_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        #print(file_content_string)

        if len(file_content_string) > MAX_CHARS:
            file_len = MAX_CHARS
            return f"{file_content_string}... File '{file_path} truncated at 10000 characters'"
        
        else:
            file_len = len(file_content_string)
            return file_content_string
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read file contents.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to get content from, relative to the working directory.",
            ),
        },
    ),
)