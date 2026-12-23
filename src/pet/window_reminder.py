from PyQt5.QtCore import Qt, QRectF, QTimer

from PyQt5.QtGui import QPainter, QColor, QPainterPath, QPen
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

BORDER_RADIUS = 15
TOOL_BAR_TOLERANCE = 40

class ReminderWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
            | Qt.WindowTransparentForInput
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_ShowWithoutActivating)  

        self.label = QLabel()
        self.label.setWordWrap(True)
        self.label.setMinimumWidth(300)
        self.label.setMaximumWidth(400)
        #self.label.setMaximumHeight(500)

        layout = QVBoxLayout()
        layout.setContentsMargins(15, 10, 15, 10)
        layout.addWidget(self.label)

        self.label.setStyleSheet(
            "color: #333; font-size: 14px; background: transparent;"
        )

        self.setLayout(layout)

        area = QApplication.primaryScreen().availableGeometry()
        x = area.width() - self.width()
        y = area.height() - self.height()
        self.move(x,y)


        self.hide_timer = QTimer(self)
        self.hide_timer.setSingleShot(True)
        self.hide_timer.timeout.connect(self.hide)




    def show_message(self, text, ms=6000):
        self.label.setText(text)
        self.layout().activate()
        self.adjustSize()
        self.set_window()
        self.show()
        self.hide_timer.start(ms)

    def set_window(self):
        area = QApplication.primaryScreen().availableGeometry()
        x = area.width() - self.width()
        y = area.bottom() - (self.height() + TOOL_BAR_TOLERANCE)
        self.move(x,y)


    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height()

        #paint the body of the window
        body = QPainterPath()
        body.addRoundedRect(QRectF(1,1,w-2,h-2), BORDER_RADIUS, BORDER_RADIUS)

        #draw the window
        painter.setPen(QPen(QColor("#003750"), 3))
        painter.setBrush(QColor("#D4E9F3"))
        #painter.opacity()
        painter.drawPath(body)