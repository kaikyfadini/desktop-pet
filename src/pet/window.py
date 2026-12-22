import random
import time

from PyQt5.QtCore import Qt, QTimer, QPoint

from PyQt5.QtSvg import QSvgWidget
from PyQt5.QtWidgets import QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QMenu

from .window_print import WindowPrint
from .actions_window import ActionWindow
from .character import Character

MOODS = {
    "Happy" : {
        "speed":1, 
        "pause": (10, 60),
        "svg": "idle.svg",
        "msg": None,
        "after": 0,
        "pause_prob": 2
    },
    "Bored" : {
        "speed": 1, 
        "pause": (50, 120),
        "svg": "idle.svg",
        "msg": "Frutiger is Bored",
        "after": 120,
        "pause_prob": 5,
        "reminder": 120
    },
    "Sad" : {
        "speed": 1, 
        "pause": (100, 200),
        "svg": "idle.svg",
        "msg": "Frutiger is sad",
        "after": 400,
        "pause_prob": 10,
        "reminder": 120
    }
            
}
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

        self.character = Character(self, WINDOW_SIZE - MARGIN, WINDOW_SIZE - MARGIN)
        x = (self.width() - self.character.width()) // 2
        y = (self.height() - self.character.height()) // 2
        self.character.move(x, y)

        self.positioning()
        

        self.bubble = WindowPrint(self)
        self.action_window = ActionWindow(self)
        #seeting random point in the screen, the companion must walk to the point
        self.target = self.pos()
        self.choose_target()

        #setting the last interaction with frutiger
        self.last_affection = time.monotonic()
        self.mood_reminder_timer = time.monotonic()
        
        
        self.pause_ticks = 0

        #inicializing mood, starts "Happy"
        self.mood = None
        self.set_mood("Happy")

        #walking timer
        self.timer = QTimer(self)
        
        self.timer.timeout.connect(self.walk)
        self.timer.start(30)

        #mood timer
        self.mood_timer = QTimer(self)
        self.mood_timer.timeout.connect(self.update_mood)
        self.mood_timer.start(1000)
     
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
            self.action_window.load("Oppened")
            #self.action_menu_opened == True
        #else:
            #self.action_menu_opened == False

    def toggle_overlap(self):
        if(self.overlapping == True):
            self.overlapping = False
            self.setWindowFlag(Qt.WindowStaysOnTopHint, self.overlapping)
            
        else:
            self.overlapping = True
            self.setWindowFlag(Qt.WindowStaysOnTopHint, self.overlapping)
        self.show()
            

# < --- menu actions --- >

    def rest(self):
        self.talk("ZZZ")

        #start a timer that count the time resting
        self.rest_started = time.monotonic()
        self.resting = True

    def waking(self):

        #how much time it rest
        self.resting_duration = time.monotonic() - self.rest_started
        print(f"Descansei por {round(self.resting_duration)} segundos")

        #make sure that the resting dont affect the last interaction
        self.last_affection += self.resting_duration
        self.resting = False

    def actionPet(self):
        self.talk("Frutiger liked it and are now happy")

        #restart the mood to happy and the mood timer 
        self.last_affection = time.monotonic()
        self.set_mood("Happy")
        self.pause_ticks = 120
        
# < --- walking setting --- >

    def choose_target(self):

        area = QApplication.primaryScreen().availableGeometry()
        x = random.randint(area.left(), area.right() - self.width())
        y = random.randint(area.top(), area.bottom() - self.height())
        self.target = QPoint(x,y)
        
    def walk(self):
        if(self.pause_ticks > 0):
            self.pause_ticks -= 1
            return

        if(self.dragging == True) or (self.resting == True) or (self.action_menu_opened == True):
            return
        dx = self.target.x() - self.x()
        dy = self.target.y() - self.y()

        pause_max = 500
        random_pause = random.randint(1, pause_max)

        #random pauses while walking, the pauses increases with the mood
        if(random_pause <= self.pause_chance):
            self.pause_ticks = random.randint(*self.pause_range)

        if abs(dx) <= self.speed and abs(dy) <= self.speed:

            self.pause_ticks = random.randint(*self.pause_range)
            self.choose_target()
            return

        step_x = max(-self.speed, min(self.speed, dx))
        step_y = max(-self.speed, min(self.speed, dy))
        self.move(self.x() + step_x, self.y() + step_y)

# < --- mood settings --- >
            
    def update_mood(self):
        # if companion is on stage resting, than the mood dont change
        if(self.resting == True):return

        elapsed = time.monotonic() - self.last_affection
        self.set_mood(self.mood_for(elapsed))

        self.mood_reminder()
        

    def mood_reminder(self):
        card = MOODS[self.mood]
        if self.mood != "Happy":
            if(round(time.monotonic() - self.mood_reminder_timer) == card["reminder"]):
                self.mood_reminder_timer = time.monotonic()
                self.talk(card["msg"])
                
                

    def set_mood(self, new):
        if new == self.mood:
            return

        self.mood = new
        card = MOODS[new]
        self.speed = card["speed"]
        self.pause_range = card["pause"]
        self.pause_chance = card["pause_prob"]
        print("Mood: ", new)
        if new != "Happy": 
            self.mood_reminder_timer = time.monotonic()
        if(card["msg"]):
            self.talk(card["msg"])
        

    def mood_for(self, elapsed):
        #function got how many seconds without petting

        choosen = "Happy"
        biggest_time = -1
        for name, card in MOODS.items():
            #if the mood started and the current after is bigger than the biggest time
            if card["after"] <= elapsed and card["after"] > biggest_time:
                choosen = name
                biggest_time = card["after"]
        #return current mood
        return choosen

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

    def positioning(self):
        area = QApplication.primaryScreen().availableGeometry()
        x = area.width() //2 - self.width() + MARGIN
        y = area.height()//2 - self.height() + MARGIN

        self.move(x,y) 