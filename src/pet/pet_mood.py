import time
import random

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtWidgets import QWidget

from .moods.mood_dictionary import MOODS
from .window_reminder import ReminderWindow

RESTARTED_PAUSE_TICKS = 120

class PetMood(QWidget):
    def __init__(self, pet):
        super().__init__()
        #setting the last interaction with frutiger
        self.pet = pet
        self.reminder_window = ReminderWindow()

        self.last_affection = time.monotonic()
        self.mood_reminder_timer = time.monotonic()
        self.talking_timer = time.monotonic()

        self.stop_timer = False

        self.mood = None
        self.set_mood("Happy")

        self.restarted_pause_ticks = 120

        #setting timer to change mood
        self.mood_timer = QTimer(self)
        self.mood_timer.timeout.connect(self.update_mood)
        self.mood_timer.start(1000)

# < --- mood settings --- >

    def restart_mood(self):
        self.pet.talk("Frutiger liked it and are now happy")

        #restart the mood to happy and the mood timer 
        self.last_affection = time.monotonic()
        self.set_mood("Happy")
        return RESTARTED_PAUSE_TICKS

    def is_resting(self, flag):
        if flag:
            self.resting_started = time.monotonic()
            self.stop_timer = True
            
        else: 
            self.stop_timer = False

            #make sure that the resting dont affect the last interaction
            tempvar = time.monotonic() - self.resting_started
            self.last_affection += tempvar
            
            return tempvar
        
    def update_mood(self):
        # if companion is on stage resting, than the mood dont change
        if(self.stop_timer == True):return

        elapsed = time.monotonic() - self.last_affection
        self.set_mood(self.mood_for(elapsed))

        self.mood_reminder()

        self.mood_talk(self.talk)
        

    def mood_reminder(self):
        card = MOODS[self.mood]
        if self.mood != "Happy":
            if(round(time.monotonic() - self.mood_reminder_timer) >= card["reminder"]):
                self.mood_reminder_timer = time.monotonic()
                self.reminder_window.show_message(card["msg"])
                
    def mood_talk(self, msg):
        
        if(round(time.monotonic() - self.talking_timer) == 80):
            random_pos = random.randint(0,len(msg) - 1)
            print("Falei")
            self.talking_timer = time.monotonic()
            self.pet.talk(msg[random_pos])            

    def set_mood(self, new):
        if new == self.mood:
            return
        
        self.mood = new
        card = MOODS[new]
        self.speed = card["speed"]
        self.pause_range = card["pause"]
        self.pause_chance = card["pause_prob"]
        self.talk = card["talk"]
        print("Mood: ", new)
        if new != "Happy": 
            self.mood_reminder_timer = time.monotonic()
        if(card["msg"]):
            self.reminder_window.show_message(card["msg"])
        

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
