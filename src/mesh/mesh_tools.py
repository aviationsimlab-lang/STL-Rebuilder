from __future__ import annotations

import trimesh


def get_mesh_report(mesh: trimesh.Trimesh) -> dict:
    return {
        "vertices": int(len(mesh.vertices)),
        "faces": int(len(mesh.faces)),
        "is_watertight": bool(mesh.is_watertight),
        "is_winding_consistent": bool(mesh.is_winding_consistent),
        "euler_number": int(mesh.euler_number),
        "bounds": mesh.bounds.tolist() if mesh.bounds is not None else None,
        "extents": mesh.extents.tolist() if mesh.extents is not None else None,
        "volume": float(mesh.volume) if mesh.is_volume else None,
    }


def repair_mesh(mesh: trimesh.Trimesh) -> trimesh.Trimesh:
    repaired = mesh.copy()

    # basic cleanup
    repaired.remove_unreferenced_vertices()

    # replace deprecated/removed remove_duplicate_faces()
    unique_mask = repaired.unique_faces()
    repaired.update_faces(unique_mask)

    # remove degenerate faces if available in this trimesh build
    nondegenerate = repaired.nondegenerate_faces()
    repaired.update_faces(nondegenerate)

    repaired.remove_unreferenced_vertices()

    # repair normals / orientation / holes
    trimesh.repair.fix_normals(repaired)
    trimesh.repair.fix_inversion(repaired)
    trimesh.repair.fill_holes(repaired)

    repaired.remove_unreferenced_vertices()
    return repaired