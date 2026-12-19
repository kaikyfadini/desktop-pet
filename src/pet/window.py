import random

from PyQt5.QtCore import Qt, QTimer, QPoint

from PyQt5.QtSvg import QSvgWidget
from PyQt5.QtWidgets import QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QMenu

from .character import Character


class PetWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Desktop Pet")
        self.resize(300, 300)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint
        )
        self.dragging = False
        self.resting = False
        self.sad = False
        
        #criando o layout
        layout = QVBoxLayout()
        #retirando as margens internas do layout
        layout.setContentsMargins(0, 0, 0, 0)

        #adicionando o personagem importado de character.py e alinhando ao centro
        layout.addWidget(Character(), alignment=Qt.AlignCenter)

        self.setLayout(layout)

        self.speed = 1
        self.target = self.pos()
        self.escolhe_alvo()

        self.frustrating_tick = 200
        self.pause_ticks = 0

        self.timer = QTimer(self)
        
        self.timer.timeout.connect(self.walk)
        self.timer.timeout.connect(self.frustration)
        self.timer.start(30)
     


    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_offset = event.globalPos() - self.frameGeometry().topLeft()
            self.dragging = True
            pass
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.drag_offset)
            pass
    def mouseReleaseEvent(self, event):
        if Qt.LeftButton:
            self.dragging = False;
            self.escolhe_alvo()
            pass
    
    def contextMenuEvent(self, event):
        self.dragging = True
        menu = QMenu(self)
        if(self.resting == False):      
            descansar = menu.addAction("Rest")
            descansar.triggered.connect(self.descanso)
        else: 
            wake = menu.addAction("Wake me")
            wake.triggered.connect(self.waking)

        pet = menu.addAction("Pet")
        pet.triggered.connect(self.actionPet)
        
        fechar = menu.addAction("Close")
        fechar.triggered.connect(self.close)


       
        menu.exec_(event.globalPos())
        self.dragging = False
        
    def descanso(self):
        print("Descansando")
        self.resting = True

    def waking(self):
        print("Acordando")
        self.resting = False

    def actionPet(self):
        print("Frutiger gostou do carinho e está feliz");
        self.pause_ticks = 120
        self.frustration = 200
        self.sad = False
        self.frustration


    def escolhe_alvo(self):
        area = QApplication.primaryScreen().availableGeometry()
        x = random.randint(area.left(), area.right() - self.width())
        y = random.randint(area.top(), area.bottom() - self.height())
        self.target = QPoint(x,y)

    #def stop(self):
        
    def walk(self):
        if(self.pause_ticks > 0):
            self.pause_ticks -= 1
            return

        if(self.dragging == True):
            return
        if(self.resting == True):
            return
        dx = self.target.x() - self.x()
        dy = self.target.y() - self.y()

        if abs(dx) <= self.speed and abs(dy) <= self.speed:

            self.pause_ticks = random.randint(10, 60)
            self.escolhe_alvo()
            return

        step_x = max(-self.speed, min(self.speed, dx))
        step_y = max(-self.speed, min(self.speed, dy))
        self.move(self.x() + step_x, self.y() + step_y)
    
    def frustration(self):
        if(self.sad == True):
            return
        if(self.frustrating_tick <= 0): 
            self.sad = True
            print("Frutiger está triste")
            return
        else: self.frustrating_tick -= 1
        