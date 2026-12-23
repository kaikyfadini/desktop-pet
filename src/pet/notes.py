import subprocess, sys

from PyQt5.QtCore import QSettings
from datetime import datetime
from pathlib import Path

from .platform_utils import open_folder

#from .actions_window import ActionWindow
DEFAULT_NOTES_DIR = Path.home() / "FrutigerNotes"

class Notes():
    def __init__(self):
        self.settings = QSettings("Frutiger", "Frutiger")
        saved = self.settings.value("notes_dir", str(DEFAULT_NOTES_DIR), type=str)
        self.notes_dir = Path(saved)

    def change_path(self, new_dir):
        self.notes_dir = Path(new_dir)
        self.settings.setValue("notes_dir", str(self.notes_dir))

        

    def open_path(self):
        #create de folder if the user click on "open notes" before create a note
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        open_folder(self.notes_dir)
    
    def save_note(self, text: str, note_name = None) -> Path:
        self.notes_dir.mkdir(parents=True, exist_ok=True)

        now = datetime.now()
        if note_name is None:
            note_name = now.strftime("%Y-%m-%d")

        file_path = self.notes_dir / f"{note_name}.txt"

        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"[{now:%H:%M}] {text}\n")

        return file_path