import os
from google.genai import types
import subprocess

def run_python_file(project: str, filename: str, args: list[str] = None) -> dict:
    import subprocess, os
    path = os.path.join(project, filename)
    try:
        result = subprocess.run(
            ["python3", path] + (args or []),
            capture_output=True,
            text=True,
        )
        return {"stdout": result.stdout, "stderr": result.stderr}
    except Exception as e:
        return {"error": str(e)}

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python script file (like 'tests.py') inside a project and return its output. Use ONLY when the user says 'run', 'execute', or 'test a file'.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "project": types.Schema(type=types.Type.STRING, description="Project folder name."),
            "filename": types.Schema(type=types.Type.STRING, description="Python file name inside the project."),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional command-line arguments.",
            ),
        },
        required=["project", "filename"],
    ),
)














































































































































