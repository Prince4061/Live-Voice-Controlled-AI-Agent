import speech_recognition as sr
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import pyttsx3
import os
from dotenv import load_dotenv

# 🔑 Load Environment Variables
load_dotenv()


if "GOOGLE_API_KEY" not in os.environ:
    print("⚠️  Warning: GOOGLE_API_KEY environment variable nahi mila.")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = ChatPromptTemplate.from_template(
    "System: You are a real-time fast voice assistant. Keep answers short and simple.\n"
    "User: {user_text}"
)

chain = prompt | llm

# 🎤 Microphone Setup
recognizer = sr.Recognizer()


# 🔊 TTS Setup (pyttsx3)
def speak(text):
    """
    Text ko voice mein convert karta hai using pyttsx3.
    """
    print("🔊 Speaking...") # Debug info
    
    # Re-initialize engine every time to avoid loop issues
    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1.0)
    
    engine.say(text)
    engine.runAndWait()

# 👂 Listen Function
def listen():
    """
    Microphone se audio sunta hai aur text mein convert karta hai.
    """
    with sr.Microphone() as source:
        print("Listening.........")
        recognizer.adjust_for_ambient_noise(source, duration=0.5) # Shor kam karne ke liye
        
        try:
            audio = recognizer.listen(source, timeout=5)
            print("Processing.......")
            text = recognizer.recognize_google(audio)
            print(f"Aapne kaha: {text}")
            return text
        except:
            print("Kuch sunai nahi diya...")
            return None

# 🚀 Main Loop
def main():
    print("🤖  Voice AI Agent Start ho raha hai...")
    
    while True:
        # 1. Suno (Listen)
        user_text = listen()
        
        if user_text:
            # Exit command
            if "exit" in user_text.lower() or "bye" in user_text.lower():
                print("👋  Bye Bye!")
                speak("Goodbye! Have a nice day.")
                break
            
            # 2. Socho (Think - LangChain)
            response = chain.invoke({"user_text": user_text})
            ai_reply = response.content
            print(f"🤖  AI: {ai_reply}")
            
            # 3. Bolo (Speak - TTS)
            speak(ai_reply)

if __name__ == "__main__":
    main()
