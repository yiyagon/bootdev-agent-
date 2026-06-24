import os
from google.genai import types

def get_file_content(project: str, filename: str) -> dict:
    import os
    path = os.path.join(project, filename)
    try:
        with open(path, "r") as f:
            return {"stdout": f.read()}
    except Exception as e:
        return {"error": str(e)}

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the content of a file inside a project. Use when the user asks to *open* or *view* a file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "project": types.Schema(type=types.Type.STRING, description="Project folder name."),
            "filename": types.Schema(type=types.Type.STRING, description="File name inside the project."),
        },
        required=["project", "filename"],
    ),
)
























