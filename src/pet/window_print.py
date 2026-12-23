from PyQt5.QtCore import Qt, QTimer, QRectF
from PyQt5.QtGui import QPainter, QColor, QPainterPath, QPen
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
TAIL_H = 8    
RADIUS = 14      
OFFSET_Y = 30   

class WindowPrint(QWidget):
    def __init__(self, pet):
        super().__init__()
        #pet position, the window must follow the pet
        self.pet = pet  
        
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.Tool
            | Qt.WindowTransparentForInput
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)  

        self.label = QLabel() #show text
        self.label.setWordWrap(True) #the text wrap at certain point
        self.label.setMaximumWidth(350)  

        self.label.setStyleSheet(
            "color: #333; font-size: 14px; background: transparent;"
        )

        layout = QVBoxLayout(self)
        
        layout.setContentsMargins(14, 10, 14, 10 + TAIL_H)
        layout.addWidget(self.label)

       
        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.hide)

    def say(self, text, ms = 3000):
        self.label.setText(text)
        self.layout().activate()
        self.adjustSize()
        self.reposition()
        self.show()
        self.hide_timer.start(ms)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height() - TAIL_H

        #paint the body of the window
        body = QPainterPath()
        body.addRoundedRect(QRectF(1,1,w-2,h-2), RADIUS, RADIUS)

        #add the tail detail on the middle
        cx = w / 2
        tail = QPainterPath()
        tail.moveTo(cx - 10, h - 1)
        tail.lineTo(cx, h + TAIL_H - 2)
        tail.lineTo(cx + 10, h - 1)
        tail.closeSubpath()

        #join both parts
        shape = body.united(tail)

        #draw the window
        painter.setPen(QPen(QColor("#003750"), 3))
        painter.setBrush(QColor("#D4E9F3"))
        #painter.opacity()
        painter.drawPath(shape)

    '''def toggle_overlap(self, flag):
        self.setWindowFlag(Qt.WindowStaysOnTopHint, flag)
        self.show()
'''
    def reposition(self):

        pet = self.pet.frameGeometry()

        x = pet.center().x() - self.width()//2
        y = pet.top() - self.height() + OFFSET_Y

        #get the area and follow the pet
        area = QApplication.primaryScreen().availableGeometry()
        x = max(area.left(), min(x, area.right() - self.width()))
        y = max(area.top(), y)
        self.move(x, y)

    def resizeEvent(self, event):

        super().resizeEvent(event)
        self.reposition()
    