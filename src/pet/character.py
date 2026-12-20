from PyQt5.QtSvg import QSvgWidget


class Character(QSvgWidget):

    def __init__(self, ww, wh):
        super().__init__()
        self.load("assets/character/idle.svg")

        self.setFixedSize(ww, wh)