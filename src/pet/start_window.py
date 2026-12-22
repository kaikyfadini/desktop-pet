from PyQt5.QtCore import Qt, QRect

from PyQt5.QtSvg import QSvgWidget
from PyQt5.QtWidgets import QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout

from .window import PetWindow
from .box import Character
WINDOW_W = 200
WINDOW_H = 200

class StartPet(QWidget):
    def  __init__(self):
        super().__init__()
        self.resize(WINDOW_H, WINDOW_H)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint
        )

        self.character = Character()

        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.character, alignment=Qt.AlignmentFlag.AlignCenter)
        self.setLayout(layout)
        area = QApplication.primaryScreen().availableGeometry()

        x = area.width() - self.width()
        y = area.height() - self.height()

        self.move(x,y)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.load_pet()
            

    def load_pet(self):
        self.pet = PetWindow()
        self.pet.show()
        self.close()