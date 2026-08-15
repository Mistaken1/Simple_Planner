from winotify import Notification, audio 
import speech_recognition
import pyaudio

def notify(title, message):
    toast = Notification(
        app_id="Stock Alert",
        title=title,
        msg=message,
        duration='short',
    )
    toast.set_audio(audio.Reminder, loop=False)
    toast.show()


