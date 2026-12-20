import sys

from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from pet.window import PetWindow
from pet.character import Character


app = QApplication(sys.argv)

pet = PetWindow()
pet.show()

sys.exit(app.exec_())