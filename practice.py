import pyautogui
import time
import os

# 1. User se input lo
song_name = input("Kaunsa gana sunna hai? (Enter song name): ")

# 2. Chrome Open karo
print("Opening Chrome...")
pyautogui.press('win')
time.sleep(1)
pyautogui.write('chrome')
time.sleep(1)
pyautogui.press('enter')

# Chrome khulne ka wait karo (thoda time lagta hai)
time.sleep(3) 

# 3. Image Recognition (PNG dhoondo)
# Note: Aapko 'search_bar.png' naam ka screenshot leke same folder me rakhna hoga
image_path = 'search_bar.png'

print(f"Looking for {image_path} on screen...")

if os.path.exists(image_path):
    try:
        # Screen par image dhoond ke uska center nikalo
        # Agar exact match chahiye to confidence parameter hata dein
        # confidence use karne ke liye 'pip install opencv-python' zaroori hai
        location = pyautogui.locateCenterOnScreen(image_path) 
        
        if location:
            print(f"Image found at: {location}")
            pyautogui.click(location) # Image pe click karo
            time.sleep(1)
            pyautogui.write(song_name) # Gana type karo
            pyautogui.press('enter')   # Search karo
        else:
            print("Image screen par nahi mili! (Try taking a new screenshot)")
            
    except Exception as e:
        print(f"Error aaya: {e}")
        print("Tip: Agar 'confidence' error hai to opencv-python install karein.")
else:
    print(f"Error: '{image_path}' file nahi mili!")
    print("Please take a screenshot of the Chrome search bar and save it as 'search_bar.png' in this folder.")
