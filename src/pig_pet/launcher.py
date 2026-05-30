from __future__ import annotations

from pathlib import Path


def _windows_text(path: Path) -> str:
    return str(Path(path))


def build_vbs_launcher(
    *,
    pythonw_path: Path,
    run_script_path: Path,
    working_directory: Path,
) -> str:
    pythonw = _windows_text(pythonw_path)
    run_script = _windows_text(run_script_path)
    cwd = _windows_text(working_directory)
    return "\n".join(
        [
            'Set shell = CreateObject("WScript.Shell")',
            'quote = Chr(34)',
            f'shell.CurrentDirectory = "{cwd}"',
            f'command = quote & "{pythonw}" & quote & " " & quote & "{run_script}" & quote',
            'shell.Run command, 0, False',
        ]
    ) + "\n"


def write_vbs_launcher(
    *,
    project_root: Path,
    pythonw_path: Path,
) -> Path:
    project_root = Path(project_root)
    launcher_path = project_root / "launch_pig_pet.vbs"
    launcher_path.write_text(
        build_vbs_launcher(
            pythonw_path=pythonw_path,
            run_script_path=project_root / "run_pig_pet.py",
            working_directory=project_root,
        ),
        encoding="utf-8",
    )
    return launcher_path
