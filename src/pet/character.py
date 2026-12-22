from PyQt5.QtSvg import QSvgWidget
from pathlib import Path

class Character(QSvgWidget):

    def __init__(self, parent, ww, wh):
        super().__init__(parent)
        BASE_DIR = Path(__file__).resolve().parents[2]
        svg_path = BASE_DIR / "assets" / "character" / "idle.svg"

        self.load(str(svg_path))
        self.resize(ww, wh)
