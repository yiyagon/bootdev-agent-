import os
from google.genai import types

def get_files_info(project: str, directory: str) -> dict:
    import os
    path = os.path.join(project, directory)
    try:
        files = os.listdir(path)
        return {"stdout": "\n".join(files)}
    except Exception as e:
        return {"error": str(e)}



schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="List file names in a directory. Use ONLY when the user says 'list' or 'show files'. Never use when the user says 'create' or 'make'.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "project": types.Schema(
                type=types.Type.STRING,
                description="Project folder name."
            ),
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Subdirectory inside the project."
            ),
        },
        required=["project", "directory"],
    ),
)





























