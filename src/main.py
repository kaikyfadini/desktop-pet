import sys

from PyQt5.QtCore import Qt

from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from pet.window import PetWindow
from pet.character import Character
from pet.start_window import StartPet

app = QApplication(sys.argv)

start = StartPet()
start.show()

#pet = PetWindow()
#pet.show()

sys.exit(app.exec_())