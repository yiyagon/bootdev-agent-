import os
from google.genai import types

def write_file(project: str, filename: str, content: str) -> dict:
    import os
    path = os.path.join(project, filename)
    try:
        with open(path, "w") as f:
            f.write(content)
        return {"stdout": f"File {filename} written successfully."}
    except Exception as e:
        return {"error": str(e)}

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Create or overwrite a file with new content. Use ONLY when the user says 'create', 'make', or 'edit a file'.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "project": types.Schema(type=types.Type.STRING, description="Project folder name."),
            "filename": types.Schema(type=types.Type.STRING, description="File name inside the project."),
            "content": types.Schema(type=types.Type.STRING, description="Content to write into the file."),
        },
        required=["project", "filename", "content"],
    ),
)














