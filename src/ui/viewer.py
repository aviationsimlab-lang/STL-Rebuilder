from __future__ import annotations

from pathlib import Path
import pyvista as pv


def show_stl(file_path: str | Path) -> None:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"STL file not found: {path}")

    mesh = pv.read(str(path))

    plotter = pv.Plotter(window_size=(1200, 800))
    plotter.set_background("#1e1e1e")

    plotter.add_text(
        f"STL Viewer - {path.name}",
        position="upper_left",
        font_size=12,
        color="white",
    )

    plotter.add_mesh(
        mesh,
        show_edges=True,
        edge_color="white",
        line_width=1,
        smooth_shading=False,
    )

    plotter.add_axes()
    plotter.show_grid(color="gray")
    plotter.show()