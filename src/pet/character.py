import random
from PyQt5.QtCore import QTimer, Qt, QPropertyAnimation, QEasingCurve, QRect

from PyQt5.QtWidgets import QWidget
from PyQt5.QtSvg import QSvgWidget
from pathlib import Path

class Character(QWidget):

    def __init__(self, parent, ww, wh):
        super().__init__(parent)
        self.resize(ww, wh)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        BASE_DIR = Path(__file__).resolve().parents[2]
        sprites = BASE_DIR / "assets" / "character" / "sprites"

        self.feet = QSvgWidget(str(sprites / "idle_foot.svg"), self)
        self.body = QSvgWidget(str(sprites / "idle_body.svg"), self)
        self.eyes_open = QSvgWidget(str(sprites / "idle_open_eyes.svg"), self)
        self.eyes_closed = QSvgWidget(str(sprites / "idle_blinking_eyes.svg"), self)
                
        for part in (self.feet, self.body, self.eyes_open, self.eyes_closed):
            part.resize(ww, wh)
            part.move(0, 0)
            part.setAttribute(Qt.WA_TransparentForMouseEvents)

        self.eyes_closed.hide()

        self.blink_timer = QTimer(self)
        self.blink_timer.setSingleShot(True)  
        self.blink_timer.timeout.connect(self.blink)
        self.schedule_blink()

        self.walk_a = QSvgWidget(str(sprites / "idle_walking_left.svg"), self)
        self.walk_b = QSvgWidget(str(sprites / "idle_walking_right.svg"), self)

        for part in (self.walk_a, self.walk_b):
            part.resize(ww, wh)
            part.move(0, 0)
            part.hide()
            part.setAttribute(Qt.WA_TransparentForMouseEvents)

        self.step = 0
        self.walk_timer = QTimer(self)
        self.walk_timer.timeout.connect(self.next_step)

        self.sleeping = QSvgWidget(str(sprites / "idle_sleeping.svg"), self)

        self.sleeping.resize(ww - 20, wh - 20)
        self.sleeping.move(0,0)
        self.sleeping.hide()
        self.sleeping.setAttribute(Qt.WA_TransparentForMouseEvents)

        base = self.sleeping.geometry()
        extra = int(base.height() * 0.08)      # 3%, bem sutil para quem dorme
        bigger = QRect(base.x(), base.y() - extra, base.width(), base.height() + extra)
        self.sleep_base = base                 # guarda para restaurar depois

        self.sleep_breath = QPropertyAnimation(self.sleeping, b"geometry", self)
        self.sleep_breath.setDuration(3000)    # respiração lenta
        self.sleep_breath.setStartValue(base)
        self.sleep_breath.setKeyValueAt(0.5, bigger)
        self.sleep_breath.setEndValue(base)
        self.sleep_breath.setEasingCurve(QEasingCurve.InOutSine)
        self.sleep_breath.setLoopCount(-1)

    def sleep(self):
        self.blink_timer.stop()
        for part in (self.feet, self.body, self.eyes_open, self.eyes_closed):
            part.hide()
        self.sleeping.show()
    
    def wake(self):
        self.sleeping.hide()
        self.start_walking()

        

    def schedule_blink(self):
        self.blink_timer.start(random.randint(1000, 4000))

    def blink(self):
        self.eyes_open.hide()
        self.eyes_closed.show()      
        QTimer.singleShot(150, self.open_eyes)    
    def open_eyes(self):
        if self.walk_timer.isActive(): return
        self.eyes_closed.hide()
        self.eyes_open.show()          
        self.schedule_blink()           

    def start_walking(self):
        self.blink_timer.stop()
        for part in (self.feet, self.body, self.eyes_open, self.eyes_closed):
            part.hide()
        self.next_step()
        self.walk_timer.start(250)

    def next_step(self):
        self.walk_a.setVisible(self.step == 0)
        self.walk_b.setVisible(self.step == 1)
        self.step = 1 - self.step        # alterna entre 0 e 1

    def stop_walking(self):
        self.walk_timer.stop()
        self.walk_a.hide()
        self.walk_b.hide()
        for part in (self.feet, self.body, self.eyes_open):
            part.show()
        self.schedule_blink()

    def sleep(self):
        self.blink_timer.stop()
        for part in (self.feet, self.body, self.eyes_open, self.eyes_closed):
            part.hide()
        self.sleeping.show()
        self.sleep_breath.start()

    def wake(self):
        self.sleep_breath.stop()
        self.sleeping.setGeometry(self.sleep_base)   # volta ao tamanho normal
        self.sleeping.hide()
        self.start_walking()