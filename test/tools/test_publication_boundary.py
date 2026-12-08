"""Detect incomplete staged imports and unsafe publication files without external services."""
import ast
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKEND = ROOT / "src" / "backend"


def test_all_absolute_application_imports_resolve_locally():
    missing = []
    for path in (BACKEND / "app").rglob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            modules = []
            if isinstance(node, ast.ImportFrom) and node.module:
                modules.append(node.module)
            elif isinstance(node, ast.Import):
                modules.extend(alias.name for alias in node.names)
            for name in modules:
                if name == "app" or name.startswith("app."):
                    module = BACKEND.joinpath(*name.split("."))
                    if not module.with_suffix(".py").is_file() and not (module / "__init__.py").is_file():
                        missing.append(f"{path.relative_to(ROOT)}: {name}")
    assert not missing, "\n".join(missing)


def test_source_has_no_original_project_path_dependency():
    forbidden = str(ROOT.parent).replace("\\", "/").casefold()
    for folder in (ROOT / "src", ROOT / "test"):
        for directory, children, files in os.walk(folder):
            children[:] = [name for name in children if name not in {"node_modules", ".next", "__pycache__"} and not name.endswith(".egg-info")]
            for name in files:
                path = Path(directory) / name
                if path.suffix in {".py", ".ts", ".tsx", ".mjs", ".json", ".ini"}:
                    assert forbidden not in path.read_text(encoding="utf-8").replace("\\", "/").casefold(), path


def test_secrets_and_generated_outputs_are_ignored():
    import subprocess

    samples = [".env", "src/backend/.env", "src/frontend/.env.local", ".venv/probe", "src/frontend/node_modules/probe", "src/frontend/.next/probe", "reports/probe.json", "history.zip"]
    result = subprocess.run(["git", "check-ignore", "--no-index", *samples], cwd=ROOT, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    assert set(result.stdout.splitlines()) == set(samples)
    allowed = subprocess.run(["git", "check-ignore", "--no-index", "src/backend/.env.example", "src/frontend/.env.example"], cwd=ROOT, capture_output=True)
    assert allowed.returncode == 1
