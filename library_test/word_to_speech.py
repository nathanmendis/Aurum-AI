import pyttsx3
import time

engine=pyttsx3.init()

voices = engine.getProperty('voices')
print(f" current voice is :{voices}")
engine.setProperty('voice', voices[1].id)
print(f"current voice is {engine.getProperty('voice')}") 
rate = engine.getProperty('rate')
print (rate)           
print("updating rateee...")
time.sleep(5)

engine.setProperty('rate', 1000)
print(f"new rate is {engine.getProperty('rate')}")


engine.say("pyttsx3 is frequently embedded in desktop assistants, automation scripts, accessibility tools, and educational software. It enables systems to provide audio feedback, read documents aloud, or deliver voice alerts without relying on cloud services. Its offline nature makes it valuable for secure environments,,remote deployments, or classrooms with limited connectivity. ")
engine.runAndWait()
   # getting details of current speaking rate
