from PyQt5.QtSvg import QSvgWidget
from pathlib import Path

class Character(QSvgWidget):

    def __init__(self, ww=200, wh=200):
        super().__init__()
        BASE_DIR = Path(__file__).resolve().parents[2]
        svg_path = BASE_DIR / "assets" / "character" / "box.svg"

        self.load(str(svg_path))
        self.setFixedSize(ww, wh)
