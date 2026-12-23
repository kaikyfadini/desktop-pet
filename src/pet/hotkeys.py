from pynput import keyboard
from PyQt5.QtCore import QObject, pyqtSignal

class GlobalHotkey(QObject):
    triggered = pyqtSignal()

    def __init__(self, combo= "<ctrl> +<alt> + ç"):
        super().__init__() 
        self.combo = combo
        self.listener = None

    def start(self):
        self.listener = keyboard.GlobalHotKeys({self.combo: self._on_hotkey})
        self.listener.start()

    def stop(self):
        if self.listener:
            self.listener.stop()
            self.listener = None
    def _on_hotkey(self):
        self.triggered.emit()