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
       
        self.pet = pet
        self.reminder_window = ReminderWindow()
           
        self.last_affection = time.monotonic() #setting the last interaction with frutiger 
        self.mood_reminder_timer = time.monotonic() #timer to activate reminder window
        self.talking_timer = time.monotonic() #timer to activate talk

        self.stop_timer = False #if the timer must be stopped

        self.mood = None
        self.set_mood("Happy")  #default mood

        #setting timer to change mood
        self.mood_timer = QTimer(self)
        self.mood_timer.timeout.connect(self.update_mood)
        self.mood_timer.start(1000)

# < --- mood settings --- >

    def restart_mood(self):
        self.reminder_window.show_message("Frutiger liked it and are now happy")

        #restart the mood to happy and last affection timer 
        self.last_affection = time.monotonic()
        self.set_mood("Happy")
        return RESTARTED_PAUSE_TICKS

    def is_resting(self, flag):
        if flag: #verifying if resting is activate to not change the mood during that time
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
                self.mood_reminder_timer = time.monotonic() #setting the reminder do "0" again
                self.reminder_window.show_message(card["msg"])
                
    def mood_talk(self, msg):
        
        if(round(time.monotonic() - self.talking_timer) == 80):
            random_pos = random.randint(0,len(msg) - 1)
            print("Falei")
            self.talking_timer = time.monotonic()
            self.pet.talk(msg[random_pos])            

    def set_mood(self, new):
        if new == self.mood: #the mood is the same, return
            return
        
        self.mood = new
        card = MOODS[new]
        #setting new mood atributes
        self.speed = card["speed"]
        self.pause_range = card["pause"]
        self.pause_chance = card["pause_prob"]
        self.talk = card["talk"]
        if new != "Happy": 
            self.mood_reminder_timer = time.monotonic()
        if(card["msg"]):
            self.reminder_window.show_message(card["msg"])
        

    def mood_for(self, elapsed):
        #function got how many seconds without petting
        choosen = "Happy"
        biggest_time = -1 #the smaller after time is 0, so biggest time must be -1 to set the mood correctly
        for name, card in MOODS.items():
            #the "if" verify if the first card[after] is smaller than the time elapsed than skip to the next card[after] 
            #if enough time has passed, than the "after" should be smaller than the passed time
            #the card[after] > biggest_time means the mood change
            if card["after"] <= elapsed and card["after"] > biggest_time:
                choosen = name
                biggest_time = card["after"]
        #return current mood
        return choosen
