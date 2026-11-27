"""Launch the E4 234 Load Flow Simulator GUI.

Run from project root:
    python -m GUI.main
"""

import os
import sys
from pathlib import Path

if "--selftest" in sys.argv:
    import traceback
    try:
        import adapter           # replace with the real name of the file you pasted
        adapter._eng()            # loads models + solver
        from NR_Solver.loadflow import indexing, power   # the lazy ones in worst_mismatch_buses
        # Best: also run a real study on a built-in sample network, e.g.
        # net = <build or load a small example Network>
        # res = engine_file.run_study(net, engine_file.StudySettings())
        # assert res.converged, res.message
        print("SELFTEST OK")
        sys.exit(0)
    except Exception:
        traceback.print_exc()
        sys.exit(1)

# Matplotlib Qt backend
os.environ.setdefault("QT_API", "pyside6")

# Add project root so both GUI and NR packages are importable
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from PySide6.QtWidgets import QApplication
from GUI.main_window import MainWindow


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()