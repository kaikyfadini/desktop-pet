import subprocess, sys

from PyQt5.QtCore import QSettings
from datetime import datetime
from pathlib import Path

#from .actions_window import ActionWindow
DEFAULT_NOTES_DIR = Path.home() / "FrutigerNotes"

class Notes():
    def __init__(self):
        self.settings = QSettings("Frutiger", "Frutiger")
        saved = self.settings.value("notes_dir", str(DEFAULT_NOTES_DIR), type=str)
        self.notes_dir = Path(saved)

    def print_note(self, text):
        self.note = text
        print(self.note)

    def change_path(self, new_dir):
        self.notes_dir = Path(new_dir)
        self.settings.setValue("notes_dir", str(self.notes_dir))
        

    def open_path(self):
        #create de folder if the user click on "open notes" before create a note
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        subprocess.run(["xdg-open", str(self.notes_dir)], check=False)
    
    def save_note(self, text: str) -> Path:
        self.notes_dir.mkdir(parents=True, exist_ok=True)

        now = datetime.now()
        file_path = self.notes_dir / f"{now:%Y-%m-%d}.txt"

        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"[{now:%H:%M}] {text}\n")

        return file_path