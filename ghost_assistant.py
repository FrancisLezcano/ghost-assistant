import threading
from gtts import gTTS
from playsound import playsound
import uuid
import os
import time
import requests
import urllib.parse

MEMORY_FILE = "memory.txt"
COMMAND_LOG_FILE = "command_log.txt"

def speak(text):
    print("🗣️ " + text)
    try:
        filename = f"voice_{uuid.uuid4()}.mp3"
        tts = gTTS(text)
        tts.save(filename)
        playsound(filename)
        os.remove(filename)
    except Exception as e:
        print("❌ Speak Error:", e)

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            return [line.strip() for line in f.readlines()]
    return []

def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        for note in memory:
            f.write(note + "\n")

def set_reminder(minutes, message):
    def remind():
        time.sleep(minutes * 60)
        speak(f"Reminder: {message}")
        print("\n🟩 Command: ", end="")
    threading.Thread(target=remind).start()

def get_weather(location):
    try:
        encoded_location = urllib.parse.quote(location)
        geocode_url = f"https://geocoding-api.open-meteo.com/v1/search?name={encoded_location}&count=1"
        geo_data = requests.get(geocode_url).json()

        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return "I couldn’t find that location."

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_data = requests.get(weather_url).json()

        if "current_weather" not in weather_data:
            return "Weather data is unavailable."

        temp = weather_data["current_weather"]["temperature"]
        wind = weather_data["current_weather"]["windspeed"]
        return f"The current temperature in {location} is {temp}°C with wind speed of {wind} km/h."

    except Exception:
        return "Sorry, I couldn't get the weather right now."

def ghost_escape_room():
    inventory = []
    drawer_open = False
    painting_moved = False
    door_unlocked = False
    speak("You wake up in a dimly lit room. There's a locked door, a desk with a drawer, and a painting on the wall.")

    while True:
        try:
            cmd = input("\n🟩 What do you want to do? ").strip().lower()
        except OSError:
            speak("Input not available in this environment.")
            break

        if cmd in ["look desk", "examine desk"]:
            speak("The desk is old and dusty. There's a single drawer. Maybe you can open it.")

        elif cmd in ["open drawer", "look drawer"]:
            if not drawer_open:
                speak("You open the drawer and find a small key.")
                inventory.append("key")
                drawer_open = True
            else:
                speak("The drawer is already open. It's empty now.")

        elif cmd in ["look painting", "examine painting"]:
            if not painting_moved:
                speak("You move the painting and discover a keypad hidden in the wall.")
                painting_moved = True
            else:
                speak("The keypad behind the painting is still there.")

        elif cmd.startswith("use "):
            item = cmd[4:]
            if item == "key":
                if "key" in inventory:
                    speak("You try the key on the door... It works! The door is now unlocked.")
                    door_unlocked = True
                    inventory.remove("key")
                else:
                    speak("You don't have the key.")
            else:
                speak(f"You can't use '{item}' here.")

        elif cmd in ["try door", "open door"]:
            if door_unlocked:
                speak("You open the door and step into freedom. You escaped!")
                break
            else:
                speak("The door is locked. You need a key.")

        elif cmd == "inventory":
            if inventory:
                speak("You are carrying: " + ", ".join(inventory))
            else:
                speak("You are not carrying anything.")

        elif cmd == "help":
            speak("Try commands like: look desk, open drawer, look painting, use key, inventory, try door")

        elif cmd == "exit":
            speak("Exiting game.")
            break

        else:
            speak("I don't understand that command.")

# 🎉 Startup
memory = load_memory()
print("👻 GHOST ASSISTANT ACTIVE — Memory Enabled")
speak("Ghost assistant online. How can I help?")
print("Type 'help' to see commands. Type 'exit' to leave.")

while True:
    cmd = input("\n🟩 Command: ").strip().lower()

    with open(COMMAND_LOG_FILE, "a") as f:
        f.write(cmd + "\n")

    if cmd == "exit":
        speak("Saving memory.")
        save_memory(memory)
        speak("Shutting down, Agent.")
        break

    elif cmd == "help":
        help_text = [
            "note [your text] — save a note",
            "read — read all notes",
            "clear — erase all notes",
            "time — show current time",
            "reminder [min] [message] — set a reminder",
            "weather [city] — get the weather",
            "search [keyword] — search notes",
            "history — last 10 commands",
            "game — play an escape room",
            "exit — close assistant"
        ]
        speak("Listing available commands.")
        for line in help_text:
            print("  " + line)
            speak(line)

    elif cmd.startswith("note "):
        content = cmd[5:].strip()
        memory.append(content)
        speak(f"Note saved: {content}")

    elif cmd == "read":
        if memory:
            speak("Reading memory.")
            for i, note in enumerate(memory, 1):
                print(f"  {i}. {note}")
                speak(note)
        else:
            speak("Memory is empty.")

    elif cmd == "clear":
        memory.clear()
        speak("All notes cleared.")

    elif cmd == "time":
        now = time.strftime("%Y-%m-%d %H:%M:%S")
        speak(f"The time is {now}")
        print(f"⏱️ Current time: {now}")

    elif cmd.startswith("reminder "):
        try:
            parts = cmd.split(" ", 2)
            minutes = int(parts[1])
            message = parts[2] if len(parts) > 2 else "No message."
            speak(f"I’ll remind you in {minutes} minutes.")
            set_reminder(minutes, message)
        except:
            speak("Format it like: reminder 5 take out the trash.")

    elif cmd.startswith("weather "):
        location = cmd[8:].strip()
        speak("Fetching weather.")
        report = get_weather(location)
        speak(report)

    elif cmd.startswith("search "):
        keyword = cmd[7:].strip().lower()
        matches = [note for note in memory if keyword in note.lower()]
        if matches:
            speak(f"I found {len(matches)} matching note(s).")
            for match in matches:
                speak(match)
        else:
            speak("No matching notes found.")

    elif cmd == "history":
        if os.path.exists(COMMAND_LOG_FILE):
            with open(COMMAND_LOG_FILE, "r") as f:
                history = f.readlines()
            speak("Here are your past commands.")
            for line in history[-10:]:
                line = line.strip()
                print("  " + line)
                speak(line)
        else:
            speak("No command history found.")

    elif cmd == "game":
        speak("Launching escape room.")
        ghost_escape_room()
        speak("Game over. Welcome back to Ghost Assistant.")

    else:
        speak("Command not recognized. Type help for options.")
