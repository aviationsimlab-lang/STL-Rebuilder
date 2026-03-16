from __future__ import annotations

from pathlib import Path
import trimesh


def load_stl(file_path: str | Path) -> trimesh.Trimesh:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"STL file not found: {path}")

    mesh = trimesh.load_mesh(path, file_type="stl")

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError("Loaded file is not a single Trimesh object.")

    # validate on load for a cleaner starting mesh
    mesh = trimesh.Trimesh(
        vertices=mesh.vertices.copy(),
        faces=mesh.faces.copy(),
        process=True,
        validate=True,
    )

    return mesh