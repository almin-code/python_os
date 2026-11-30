import webbrowser
from plyer import notification
import time
import threading

webbrowser.get("/usr/bin/firefox").open("https://flowzee.co")

def sendNotification():
    while True:
        notification.notify(
            title="Currently you're on the work",
            message="Don't give up from your dreams",
            timeout=3
        )
        time.sleep(5)

notfthreading = threading.Thread(target=sendNotification)
notfthreading.start()

print("Your work time is already started")