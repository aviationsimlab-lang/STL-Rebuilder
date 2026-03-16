from __future__ import annotations

from pathlib import Path
import trimesh


def export_stl(mesh: trimesh.Trimesh, output_path: str | Path) -> None:
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    mesh.export(path, file_type="stl")