from tkinter import font
import webbrowser as wb
import speech_recognition as sr
import pyttsx3

def main():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("say something...")
        audio=r.listen(source)
        try:
            print("Recognizing new..")
            text=str(r.recognize_google(audio))
            label_font=font.Front(weight="bold",family="times new roman",size=10)
            Label(r1,text=text,font=label_font).place(relx=0.5,rely=0.35)
        except Exception as e:
            print("Error:"+str(e))
def main2():
    r=sr.Recognizer()
    url=""
    with sr.Microphone() as source:
        print("speak...,It is the google search..,what do you want to search..")
        audio=r.listen(source)
        try:
            get=r.recize_google(audio)
            print(get)
            label_font=font.Font(weight="bold",family="times new roman",size=10)
            Label(r1,text=get,font=label_font).place(relx=0.5,rely=0.45)
            we.get().open_new(url+get)
        except sr.unknown value Error:
            print("error")
        
         except sr.RequestError as e:
             print("failed".format(e))
        except:
            print("microphone not detected")


def main3():
    r=sr.Recognizer()
    url=""
    with sr.Microphone() as source:
        print("speak...,It is the google search..,what do you want to search..")
        audio=r.listen(source)
        try:
            get=r.recize_google(audio)
            print(get)
            label_font=font.Font(weight="bold",family="times new roman",size=10)
            Label(r1,text=get,font=label_font).place(relx=0.5,rely=0.55)
            we.get().open_new(url+get)
        except sr.unknown value Error:
            print("error")
        
         except sr.RequestError as e:
             print("failed".format(e))
        except:
            print("microphone not detected")

            
