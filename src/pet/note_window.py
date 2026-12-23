from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QWidget, 
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
    QApplication,
    QPlainTextEdit
)
from .window_reminder import ReminderWindow
from .notes import Notes

WINDOW_W = 300
WINDOW_H = 500


class NoteWindow(QWidget):
    def __init__(self):
        super().__init__()
        #self.menu = action_window
        self.notes = Notes()
        self.reminder_window = ReminderWindow()

        self.resize(WINDOW_W, WINDOW_H)

        self.setWindowFlags(
            Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 0, 20, 0)

        
        buttons = [
                ("Save Note", self.save_note),
                ("Cancel", self.close_window),
                ("Help", self.help)
            ]
            

        button_layout = QHBoxLayout()
    
        for text, callback in buttons:
            button = QPushButton(text)
            button.clicked.connect(callback)
            button_layout.addWidget(button) 

        text_layout = QVBoxLayout()
        self.top_label = QLabel()
        self.bottom_label = QLabel()
        self.bottom_label.setText("Write Your Note")
        self.top_label.setText("Insert title")

        self.title = QLineEdit()
        self.note_text = QPlainTextEdit()
        for item in (self.top_label, self.title, self.bottom_label, self.note_text):
            text_layout.addWidget(item)
        for part in (text_layout, button_layout):
            layout.addLayout(part)

        self.setLayout(layout)

        
    def load(self):
        area = QApplication.primaryScreen().availableGeometry()
        x = (area.width() //2)
        y = (area.bottom() //2) 
        self.move(x,y)
        self.show()

    def save_note(self):
        text = self.note_text.toPlainText()
        title = self.title.text()
        self.notes.save_note(text, title)
        self.reminder_window.show_message("Note registered!")
        self.close_window()
    def close_window(self):
        self.close()


    
    def help(self):
        self.reminder_window.show_message("If you already created a note with especific title, " \
        "yout new note will be saved on the same TXT archive. If u not set an title, " \
        "than the note will be save with date", 10000)