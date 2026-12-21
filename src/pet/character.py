from PyQt5.QtSvg import QSvgWidget


class Character(QSvgWidget):

    def __init__(self, parent, ww, wh):
        super().__init__(parent)
        self.load("assets/character/idle.svg")

        self.resize(ww, wh)