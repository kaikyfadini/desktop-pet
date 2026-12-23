import subprocess, sys

from PyQt5.QtCore import Qt, QTimer, QRectF
from PyQt5.QtGui import QPainter, QColor, QPainterPath, QPen
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QInputDialog, QFileDialog


from .notes import Notes
from .window_reminder import ReminderWindow

WINDOW_W = 400
WINDOW_H = 400

class ActionWindow(QWidget):
    def __init__(self, pet):
        super().__init__()
        self.pet = pet
        self.reminder_window = ReminderWindow()
        self.note = Notes()
        self.resize(WINDOW_H, WINDOW_H)
        self.setWindowFlags(
             Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        options = [
        ("Create a new Note", self.new_note),
        ("Check my PC performance", self.performance),
        ("Add a Reminder", self.reminder),
        ("Open my Notes", self.open_notes),
        ("Change Notes Path", self.notes_path)
        ]
                
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)

        for text, callback in options:
            button = QPushButton(text)
            button.clicked.connect(callback)
            layout.addWidget(button)

        self.setStyleSheet("""
            QPushButton {
                 background: qlineargradient(
                    x1: 0, y1: 0,
                    x2: 1, y2: 0,
                    stop: 0 #A0F2EB,
                    stop: 1 #10B4A6
                );  
                opacity: 0.7;
                border: 3px solid #00666D;
                border-radius: 8px;
                padding: 8px;
                min-height: 24px;
            }
            QPushButton:hover {
                background: qlineargradient(
                        x1: 0, y1: 0,
                        x2: 1, y2: 0,
                        stop: 1 #A0F2EB,
                        stop: 0 #10B4A6
                    );  
            }
        """)
    def load(self, text):
        pet_pos = self.pet.frameGeometry()

        x = pet_pos.center().x()
        y = pet_pos.top()

        area = QApplication.primaryScreen().availableGeometry()
        x = max(area.left(), min(x, area.right() - self.width()))
        y = max(area.top(), y)
        self.move(x, y)
        self.show()


    def new_note(self):
        text, ok = QInputDialog.getMultiLineText(self, "New Note", "Write yout note: ")
        if ok and text.strip():
            self.note.save_note(text.strip())
            self.reminder_window.show_message("Note registered!")



    def performance(self):
        print("performance")
    def reminder(self):
        print("Added")
    def open_notes(self):
        self.reminder_window.show_message("Openning your notes...")
        self.note.open_path()
        self.close()

    def notes_path(self):
        folder = QFileDialog.getExistingDirectory(
            self, "Choose the notes folder", str(self.note.notes_dir)
        )
        if folder:
            self.note.change_path(folder)
            self.reminder_window.show_message("Path suscefully changed!")

'''if __name__ == "__main__":
    import sys
    from PyQt5.QtWidgets import QApplication

    app = QApplication(sys.argv)
    w = ActionWindow(None)   # None porque ainda não usamos o pet
    sys.exit(app.exec_())
    #def loadWindow(self):
'''