from __future__ import annotations

import argparse
from ui.viewer import show_stl


def main() -> None:
    parser = argparse.ArgumentParser(description="STL Viewer")
    parser.add_argument("input", help="Path to STL file")
    args = parser.parse_args()

    show_stl(args.input)


if __name__ == "__main__":
    main()