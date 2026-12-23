import random
import time

from PyQt5.QtCore import Qt, QTimer, QPoint

from PyQt5.QtSvg import QSvgWidget
from PyQt5.QtWidgets import QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QMenu

from .window_print import WindowPrint
from .pet_mood import PetMood
from .actions_window import ActionWindow
from .character import Character
from .window_reminder import ReminderWindow

WINDOW_SIZE = 200 
MARGIN = 50

class PetWindow(QWidget):
    #setting pet inicialization
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Frutiger")
        self.resize(WINDOW_SIZE, WINDOW_SIZE)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setStyleSheet("background: transparent;")
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint
        )
        self.action_menu_opened = False
        self.overlapping = True
        self.dragging = False
        self.resting = False
        self.is_walking = True

        self.character = Character(self, WINDOW_SIZE - MARGIN, WINDOW_SIZE - MARGIN)
        x = (self.width() - self.character.width()) // 2
        y = (self.height() - self.character.height()) // 2
        self.character.move(x, y)

        self.positioning()
        

        self.bubble = WindowPrint(self)
        self.action_window = ActionWindow(self)
        self.window_reminder = ReminderWindow()
        self.pet_mood = PetMood(self)
        #seeting random point in the screen, the companion must walk to the point
        self.target = self.pos()
        self.choose_target()
        
        self.pause_ticks = 0

        #walking timer
        self.timer = QTimer(self)
        
        self.timer.timeout.connect(self.walk)
        self.timer.start(30)


# < --- drag system --- >

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            #where in the window you clicked
            self.drag_offset = event.globalPos() - self.frameGeometry().topLeft()
            self.dragging = True
            pass
    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.LeftButton:
            #moving based on where did you click
            self.move(event.globalPos() - self.drag_offset)
            pass
    def mouseReleaseEvent(self, event):
        if  event.button() == Qt.LeftButton:
            self.dragging = False;
            self.choose_target()
            pass
    

# < --- menu --- >

    def contextMenuEvent(self, event):
        #interaction menu and close window
        self.dragging = True
        menu = QMenu(self)

        #resting will only be able if it not resting yet
        if(self.resting == False):      
            rest = menu.addAction("Rest")
            rest.triggered.connect(self.rest)
        else: 
            wake = menu.addAction("Wake me")
            wake.triggered.connect(self.waking)

        pet = menu.addAction("Pet")
        pet.triggered.connect(self.actionPet)

        if(self.overlapping):
            action = menu.addAction("Separe")
        else:
            action = menu.addAction("Overlap")
        action.triggered.connect(self.toggle_overlap)

        new_menu = menu.addAction("Actions")
        new_menu.triggered.connect(self.open_action_window)

        fechar = menu.addAction("Close")
        fechar.triggered.connect(self.close)


       
        menu.exec_(event.globalPos())

        #walking again
        self.dragging = False

    def open_action_window(self):
        if(self.action_menu_opened == False):
            self.action_window.load()
            #self.action_menu_opened == True
        #else:
            #self.action_menu_opened == False

    def toggle_overlap(self):
        self.overlapping = not self.overlapping

        self.setWindowFlag(
            Qt.WindowStaysOnTopHint,
            self.overlapping
        )

        self.bubble.setWindowFlag(
            Qt.WindowStaysOnTopHint,
            self.overlapping
        )

        self.show()

        if self.bubble.isVisible():
            self.bubble.show()
            

# < --- menu actions --- >

    def rest(self):
        self.talk("ZZZ")
        self.resting = True
        self.pet_mood.is_resting(self.resting) #tells to pet_mood that frutiger is resting and the mood should not change
        self.window_reminder.show_message("Frutiger is resting. Wake it with Right click")
        self.character.sleep() #play sleeping animation

    def waking(self):
        self.resting = False
        self.resting_duration = self.pet_mood.is_resting(self.resting)         #how much time it rest
        self.character.wake()
        print(f"Descansei por {round(self.resting_duration)} segundos")

        

    def actionPet(self):
        self.pause_ticks = self.pet_mood.restart_mood()
        
# < --- walking setting --- >

    def choose_target(self):    #get a random point in the screen
        area = QApplication.primaryScreen().availableGeometry()
        x = random.randint(area.left(), area.right() - self.width())
        y = random.randint(area.top(), area.bottom() - self.height())
        self.target = QPoint(x,y)
        
    def walk(self):

        if(self.pause_ticks > 0): #if Frutiger is stationary
            self.pause_ticks -= 1 #tick decrease by 1 every clock
            self.set_walking(False)
            return

        if(self.dragging == True) or (self.resting == True) or (self.action_menu_opened == True):
            self.set_walking(False)
            return
        
        dx = self.target.x() - self.x()
        dy = self.target.y() - self.y()

        pause_max = 500
        random_pause = random.randint(1, pause_max)

        #random pauses while walking, the pauses increases with the mood
        if(random_pause <= self.pet_mood.pause_chance):
            self.pause_ticks = random.randint(*self.pet_mood.pause_range)
            self.set_walking(False)
            return

        if abs(dx) <= self.pet_mood.speed and abs(dy) <= self.pet_mood.speed:

            self.pause_ticks = random.randint(*self.pet_mood.pause_range)
            self.choose_target()
            self.set_walking(False)
            return

        step_x = max(-self.pet_mood.speed, min(self.pet_mood.speed, dx))
        step_y = max(-self.pet_mood.speed, min(self.pet_mood.speed, dy))
        self.move(self.x() + step_x, self.y() + step_y)
        self.set_walking(True)
        
    def set_walking(self, walking): #function to call the walking animation correctly
        if walking == self.is_walking:return
        self.is_walking = walking
        if walking:
            self.character.start_walking()
        else:
            self.character.stop_walking()

# < --- positioning the talk bubble --- >

    def moveEvent(self, event):
        super().moveEvent(event)
        if hasattr(self, "bubble"):
            self.bubble.reposition()
    def closeEvent(self, event):
        self.bubble.close()
        super().closeEvent(event)



# < --- Talk function --- >

    def talk(self, text):
        self.bubble.say(text)

#< --- positioning Frutiger when spawn --- >
    def positioning(self):
        area = QApplication.primaryScreen().availableGeometry()
        x = area.width() //2 - self.width() + MARGIN
        y = area.height()//2 - self.height() + MARGIN

        self.move(x,y) 

