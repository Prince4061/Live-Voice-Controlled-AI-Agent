import speech_recognition as sr
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
import pyttsx3
import os
from dotenv import load_dotenv
import pyautogui
import time
import pywhatkit

# 🔑 Load Environment Variables
load_dotenv()


if "GOOGLE_API_KEY" not in os.environ:
    print("⚠️  Warning: GOOGLE_API_KEY environment variable nahi mila.")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

@tool
def open_chrome(search_query: str = None):
    """Opens Google Chrome using PyAutoGUI and optionally searches for a query or opens a website."""
    print("Tool Triggered: Opening Chrome...")
    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write('google chrome')
    time.sleep(1)
    pyautogui.press('enter')

    if search_query:
        time.sleep(2)  # Wait for Chrome to open
        pyautogui.write(search_query)
        time.sleep(0.5)
        pyautogui.press('enter')
        return f"Chrome opened and searched for {search_query}"

    return "Chrome opened successfully"

@tool
def search_youtube(query: str):
    """Opens YouTube in Chrome and searches for the given query."""
    print(f"Tool Triggered: Searching YouTube for {query}...")
    pyautogui.press('win')
    time.sleep(1)
    pyautogui.write('google chrome')
    time.sleep(1)
    pyautogui.press('enter')
    
    time.sleep(2)
    # Format query for URL
    query = query.replace(' ', '+')
    pyautogui.write(f"https://www.youtube.com/results?search_query={query}")
    time.sleep(0.5)
    pyautogui.press('enter')
    return f"Searched for {query} on YouTube"

@tool
def play_youtube(query: str):
    """Plays a video on YouTube for the given query."""
    print(f"Tool Triggered: Playing {query} on YouTube...")
    pywhatkit.playonyt(query)
    return f"Playing {query} on YouTube"

tools = [open_chrome, search_youtube, play_youtube]
llm_with_tools = llm.bind_tools(tools)

prompt = ChatPromptTemplate.from_template(
    "System: You are a Jarvis 3.0. made by prince sir. You have access to tools to open applications. "
    "If the user asks to open chrome, use the `open_chrome` tool. "
    "If the user asks to search specifically on YouTube, use the `search_youtube` tool. "
    "If the user asks to play a video on YouTube, use the `play_youtube` tool. "
    "Keep other answers short and simple.\n"
    "User: {user_text}"
)

chain = prompt | llm_with_tools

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
    print("JArvis ...Start ho raha hai...")
    
    while True:
        # 1. Suno (Listen)
        user_text = listen()
        
        if user_text:
            # Exit command
            if "exit" in user_text.lower() or "bye" in user_text.lower():
                print("Bye Bye!")
                speak("Goodbye! Have a nice day.")
                break
            
            # 2. Socho (Think - LangChain with Tools)
            response = chain.invoke({"user_text": user_text})
            
            # Check for tool calls
            if response.tool_calls:
                for tool_call in response.tool_calls:
                    if tool_call['name'] == 'open_chrome':
                        speak("Opening Google Chrome...")
                        open_chrome.invoke(tool_call['args'])
                    elif tool_call['name'] == 'search_youtube':
                        speak("Searching on YouTube...")
                        search_youtube.invoke(tool_call['args'])
                    elif tool_call['name'] == 'play_youtube':
                        speak("Playing on YouTube...")
                        play_youtube.invoke(tool_call['args'])
                # Optionally, you can feed the result back to the LLM, but for now we just execute.
            else:
                ai_reply = response.content
                print(f"AI: {ai_reply}")
                speak(ai_reply)

if __name__ == "__main__":
    main()
