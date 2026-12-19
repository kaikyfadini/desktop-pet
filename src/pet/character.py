from PyQt5.QtSvg import QSvgWidget


class Character(QSvgWidget):

    def __init__(self):
        super().__init__()

        self.load("assets/character/idle.svg")

        self.setFixedSize(150, 150)