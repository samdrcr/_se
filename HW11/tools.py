"""Tools the agent can ask for. Plain Python functions + JSON schemas + one dispatcher."""
import ast
import operator
from pathlib import Path

ROOT = Path.cwd().resolve()   # tools may only touch files under the folder you start in
MAX_READ = 4000               # characters returned by read_file

_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod, ast.Pow: operator.pow,
    ast.USub: operator.neg, ast.UAdd: operator.pos,
}


def calculator(expression: str):
    """Evaluate arithmetic safely by walking the parsed tree (never eval())."""
    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, (int, float))
                and not isinstance(node.value, bool)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            left, right = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("exponent too large")
            return _OPS[type(node.op)](left, right)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.operand))
        raise ValueError("only numbers and + - * / // % ** are allowed")
    return ev(ast.parse(expression.strip(), mode="eval"))


def _safe_path(path: str) -> Path:
    p = (ROOT / path).resolve()
    if p != ROOT and ROOT not in p.parents:
        raise PermissionError("path is outside the working folder")
    if any(part.startswith(".") for part in p.relative_to(ROOT).parts):
        raise PermissionError("hidden files and folders are off limits")
    return p


def list_dir(path: str = "."):
    p = _safe_path(path)
    names = sorted(
        (c.name + "/" if c.is_dir() else c.name)
        for c in p.iterdir() if not c.name.startswith(".")
    )
    return "\n".join(names) or "(empty folder)"


def read_file(path: str):
    text = _safe_path(path).read_text(encoding="utf-8", errors="replace")
    if len(text) > MAX_READ:
        return text[:MAX_READ] + f"\n...[cut off at {MAX_READ} characters]"
    return text


def word_count(path: str):
    text = _safe_path(path).read_text(encoding="utf-8", errors="replace")
    return f"{len(text.split())} words, {len(text)} characters"


TOOLS = {
    "calculator": calculator,
    "list_dir": list_dir,
    "read_file": read_file,
    "word_count": word_count,
}

SCHEMAS = [
    {
        "name": "calculator",
        "description": "Evaluate an arithmetic expression such as '2*(3+4)'. "
                       "Supports + - * / // % ** and parentheses.",
        "input_schema": {"type": "object",
                         "properties": {"expression": {"type": "string"}},
                         "required": ["expression"]},
    },
    {
        "name": "list_dir",
        "description": "List the files and folders inside a directory (default: current folder).",
        "input_schema": {"type": "object",
                         "properties": {"path": {"type": "string"}}},
    },
    {
        "name": "read_file",
        "description": "Read a text file and return up to 4000 characters of it.",
        "input_schema": {"type": "object",
                         "properties": {"path": {"type": "string"}},
                         "required": ["path"]},
    },
    {
        "name": "word_count",
        "description": "Count the words and characters in a text file.",
        "input_schema": {"type": "object",
                         "properties": {"path": {"type": "string"}},
                         "required": ["path"]},
    },
]


def run_tool(name: str, args: dict) -> str:
    """Run a tool and ALWAYS return text. Errors become 'ERROR: ...' so the model can react."""
    if name not in TOOLS:
        return f"ERROR: unknown tool {name!r}"
    try:
        return str(TOOLS[name](**args))
    except Exception as e:  # noqa: BLE001 - the model should see every failure
        return f"ERROR: {type(e).__name__}: {e}"
