import threading

def run_in_thread(task):
    """
    Runs a function in a background thread
    to prevent Tkinter UI freezing.
    """
    thread = threading.Thread(target=task)
    thread.daemon = True
    thread.start()
