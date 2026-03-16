from __future__ import annotations

import argparse
from pathlib import Path
from fileio.stl_loader import load_stl
from mesh.mesh_tools import get_mesh_report, repair_mesh
from mesh.mesh_export import export_stl


def main() -> None:
    parser = argparse.ArgumentParser(description="STL Rebuilder")
    parser.add_argument("input", help="Path to input STL file")
    parser.add_argument("--repair", action="store_true", help="Repair the mesh")
    parser.add_argument("--out", help="Path to output STL file")
    args = parser.parse_args()

    mesh = load_stl(args.input)
    report = get_mesh_report(mesh)

    print("\n=== ORIGINAL MESH REPORT ===")
    for key, value in report.items():
        print(f"{key}: {value}")

    if args.repair:
        repaired = repair_mesh(mesh)
        repaired_report = get_mesh_report(repaired)

        print("\n=== REPAIRED MESH REPORT ===")
        for key, value in repaired_report.items():
            print(f"{key}: {value}")

        if args.out:
            export_stl(repaired, args.out)
            print(f"\nRepaired STL exported to: {Path(args.out).resolve()}")


if __name__ == "__main__":
    main()