#creer mon assistant
#from langchain import OpenAI
import pyttsx3
import webbrowser

 
engine = pyttsx3.init()
engine.say("Bonjour Barry, ton assistant est prêt.")
engine.runAndWait()




""" 
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
 
   
def executer_commande(commande):
    if "youtube" in commande:
        speak("Ouvrir YouTube pour moi")
        webbrowser.open("https://www.youtube.com")
    elif "meteo" in commande:
        speak("voici la météo la meteo du jour")
        webbrowser.open("https://www.meteo.fr")
    else:
        speak("Je ne connais pas cette commande")

user_commande = input("Quelle commande voulez-vous exécuter ? ")
executer_commande(user_commande)
         """
        
        
        
        
