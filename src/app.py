from __future__ import annotations

import sys
from pathlib import Path

import pyvista as pv
from pyvistaqt import QtInteractor

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QFileDialog,
    QPushButton,
    QVBoxLayout,
    QWidget,
    QHBoxLayout,
)

from fileio.stl_loader import load_stl
from mesh.mesh_tools import repair_mesh
from mesh.mesh_export import export_stl


class STLViewer(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("STL Rebuilder")
        self.setMinimumSize(1200, 800)

        self.mesh = None

        # central widget
        self.frame = QWidget()
        self.setCentralWidget(self.frame)

        layout = QVBoxLayout()
        self.frame.setLayout(layout)

        # buttons
        button_layout = QHBoxLayout()

        self.open_btn = QPushButton("Open STL")
        self.repair_btn = QPushButton("Repair Mesh")
        self.save_btn = QPushButton("Save STL")

        button_layout.addWidget(self.open_btn)
        button_layout.addWidget(self.repair_btn)
        button_layout.addWidget(self.save_btn)

        layout.addLayout(button_layout)

        # 3D viewer
        self.plotter = QtInteractor(self.frame)
        layout.addWidget(self.plotter.interactor)

        self.plotter.set_background("#1e1e1e")
        self.plotter.add_axes()

        # connect buttons
        self.open_btn.clicked.connect(self.open_file)
        self.repair_btn.clicked.connect(self.repair_current_mesh)
        self.save_btn.clicked.connect(self.save_mesh)

    def open_file(self):

        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open STL",
            "",
            "STL Files (*.stl)",
        )

        if not file_path:
            return

        self.mesh = load_stl(file_path)

        self.plotter.clear()
        self.plotter.add_axes()

        pv_mesh = pv.wrap(self.mesh)

        self.plotter.add_mesh(
            pv_mesh,
            show_edges=True,
            edge_color="white",
        )

        self.plotter.reset_camera()

    def repair_current_mesh(self):

        if self.mesh is None:
            return

        self.mesh = repair_mesh(self.mesh)

        self.plotter.clear()
        self.plotter.add_axes()

        pv_mesh = pv.wrap(self.mesh)

        self.plotter.add_mesh(
            pv_mesh,
            show_edges=True,
            edge_color="white",
        )

        self.plotter.reset_camera()

    def save_mesh(self):

        if self.mesh is None:
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save STL",
            "",
            "STL Files (*.stl)",
        )

        if not file_path:
            return

        export_stl(self.mesh, file_path)


def main():

    app = QApplication(sys.argv)

    window = STLViewer()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()