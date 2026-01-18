import pystray
from PIL import Image, ImageDraw
import keyboard
import pyperclip
import time
import threading
import sys
import logging
import os
import tempfile
from tts_engine import text_to_speech, play_audio

# Setup Logging
log_file = os.path.join(tempfile.gettempdir(), 'MagicWispr_debug.log')
logging.basicConfig(
    filename=log_file,
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filemode='a'
)

# Configuration
HOTKEY = "ctrl+shift+f12"

logging.info("--------------------------------------------------")
logging.info(f"Application Started. Hotkey: {HOTKEY}")
print(f"Starting application... Press {HOTKEY} to read selected text.")

def create_image(width, height, color1, color2):
    # Generate an image for the tray icon
    image = Image.new('RGB', (width, height), color1)
    dc = ImageDraw.Draw(image)
    dc.rectangle(
        (width // 2, 0, width, height // 2),
        fill=color2)
    dc.rectangle(
        (0, height // 2, width // 2, height),
        fill=color2)
    return image

def on_quit(icon, item):
    logging.info("Exiting application via tray.")
    icon.stop()
    sys.exit()

def read_selection():
    """
    Captures selected text and reads it aloud.
    """
    logging.info("Hotkey triggered!")
    print("Hotkey triggered!")
    
    # technique: Simulate Ctrl+C
    time.sleep(0.1) 
    
    # Release modifiers to ensure clean ctrl+c
    # keyboard.send('ctrl+c') handles it, but robust logging helps
    try:
        # Clear clipboard first to avoid reading old data!
        pyperclip.copy("")
        
        # Explicitly release modifiers (Shift/F12) so we don't send Ctrl+Shift+C
        keyboard.release('shift')
        keyboard.release('f12')
        keyboard.release('alt') # Just in case
        time.sleep(0.05)
        
        # Now clean copy
        keyboard.send('ctrl+c')
        
        # Wait up to 0.5 seconds for clipboard loop to update
        for _ in range(10):
            time.sleep(0.05)
            text = pyperclip.paste()
            if text:
                break
        
        if text:
            # Basic sanity check to identify if clipboard is actually new
            logging.info(f"Clipboard captured ({len(text)} chars): {text[:50]}...")
            print(f"Reading: {text[:50]}...") 
            
            # Send to TTS (Running in thread to not block UI/Hooks)
            def process_audio():
                try:
                    logging.info("Sending text to TTS engine...")
                    audio_data = text_to_speech(text)
                    if audio_data:
                        logging.info("TTS success. Playing audio...")
                        play_audio(audio_data)
                        logging.info("Playback started.")
                    else:
                        logging.error("TTS returned None (Failure). Check credentials or API quota.")
                except Exception as e:
                    logging.error(f"Error in process_audio thread: {e}", exc_info=True)
            
            threading.Thread(target=process_audio).start()
            
        else:
            logging.warning("Clipboard is empty or could not be read.")
            print("No text found in clipboard.")
            
    except Exception as e:
        logging.error(f"Error accessing clipboard or hotkey handling: {e}", exc_info=True)
        print(f"Error: {e}")

def setup_hotkeys():
    try:
        # suppress=True prevents the pressed key from being sent to the active app
        # This fixes the issue where Outlook tries to Print when you press the hotkey.
        keyboard.add_hotkey(HOTKEY, read_selection, suppress=True)
        logging.info("Hotkey registered successfully (suppressed).")
    except Exception as e:
        logging.error(f"Failed to register hotkey: {e}", exc_info=True)

def main():
    try:
        # Setup Hotkeys
        setup_hotkeys()

        # Setup System Tray
        logging.info("Setting up system tray icon...")
        icon = pystray.Icon("WisprClone", create_image(64, 64, 'black', 'white'), "Wispr Clone")
        icon.menu = pystray.Menu(
            pystray.MenuItem('Exit', on_quit)
        )

        logging.info("Entering main loop.")
        # Run the tray icon (blocking)
        icon.run()
    except Exception as e:
        logging.critical(f"Unhandled exception in main: {e}", exc_info=True)

if __name__ == "__main__":
    main()
