# 👻 Ghost Assistant

**Ghost Assistant** is a command-line virtual assistant written in Python, powered by memory, voice output, external data fetching, and modular tools. Designed for local offline use and smart automation, Ghost is the foundation for an evolving AI-driven productivity system.

---

## 🚀 Features

- 🧠 File-based memory system that recalls input between sessions
- 🎤 Voice output using Google Text-to-Speech (`gTTS`)
- 🌦️ Fetches external data (e.g., weather)
- 🎮 Built-in escape room / text-based game engine
- 📝 Command logging (`command_log.txt`)
- 📁 Lightweight and runs in the Windows Command Prompt
- 🧩 Modular architecture for adding features like:
  - AI agent routing
  - Scheduling tasks
  - Job automation
  - More games and interactive tools

---

## 📁 Project Structure

ghost-assistant/
│
├── ghost_assistant.py # Main assistant script
├── memory.txt # Stores memory (persistent)
├── command_log.txt # Stores logs of commands used
├── rename_files.py # Utility script (used for cleanup or renaming)
├── greet.bat / greet2.bat # Optional launch scripts
├── voice_*.mp3 # Temporary audio files (auto-deleted)
├── manifest/ # (If used for other features)
└── README.md # This file


---

## 🛠️ Requirements

Install the required Python packages with:

```bash
pip install gTTS playsound

▶️ How to Run
Open Command Prompt

Navigate to your folder:

cd path\to\yourname\ghost-assistant


Run the assistant:

python ghost_assistant.py

📌 Notes
Ghost runs entirely on your machine. Internet is only used for features like weather.

Temporary .mp3 files are automatically deleted after playback.

You can extend Ghost with new games, tools, or automation modules.

🧠 Inspiration
This assistant is part of a larger vision to automate workflows, manage multiple remote jobs, and eventually interface with powerful AI agents — all while staying local and user-controlled.

💬 Author
Francis Lezcano
Built with purpose, persistence, and Python.

📄 License
MIT License
Free to modify and use for personal or open-source projects.
