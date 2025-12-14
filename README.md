🛡️ Process Monitoring Antivirus (EDR Simulator)

A Python‑based process monitoring antivirus for Windows that behaves like a lightweight Endpoint Detection & Response (EDR) system.

It monitors running processes in real time, analyzes executables, optionally checks VirusTotal reputation, and automatically reacts based on configurable security policies.

🎓 Educational / defensive project only
No real malware is used. A fake malware executable is provided for safe testing.

📌 Features

Live Task‑Manager‑like terminal UI

Real‑time monitoring of:

Process name

PID

CPU usage

Memory usage

Executable analysis:

Locate executable path

Compute SHA‑256 hash

Query VirusTotal (public API)

Policy‑based reactions:

Kill process

Quarantine executable

Log alerts

Continuous monitoring (detects re‑execution)

🧱 Project Structure
process-monitoring-antivirus/
│
├── antivirus/
│   ├── main.py
│   ├── monitor/
│   ├── scanner/
│   ├── responder/
│   ├── config/
│   ├── quarantine/
│   ├── logs/
│   └── requirements.txt
│
├── malware_test/
│   └── virus.py
│
├── README.md
└── .gitignore

🧰 Requirements

Windows 11

Python 3.10+

Normal user privileges (no admin required)

⚙️ Installation (Antivirus)
bash
git clone https://github.com/<your-username>/process-monitoring-antivirus.git
cd process-monitoring-antivirus/antivirus
pip install -r requirements.txt


🔑 VirusTotal API Configuration (Optional but Recommended)

Get a free API key from:
https://www.virustotal.com

Create the file:

antivirus/config/settings.py


Add the following:

VT_API_KEY = "PASTE_YOUR_API_KEY_HERE"
REFRESH_INTERVAL = 2
QUARANTINE_DIR = "quarantine/"


⚠️ Do NOT commit this file to GitHub (it is ignored by .gitignore).

▶️ Run the Antivirus

From the antivirus folder:

python main.py


You should see:

🛡️ Process Monitoring Antivirus Started


and a live updating table similar to Windows Task Manager.

🧪 Creating & Testing Fake Malware (Safe)

This project uses a fake malware executable to test detection and response.

1️⃣ Create Fake Malware Source

Go to:

process-monitoring-antivirus/malware_test/


File: virus.py

import time

print("Fake malware running...")
while True:
    time.sleep(1)

2️⃣ Build Fake Malware Executable

Install PyInstaller:

pip install pyinstaller


Build the executable:

pyinstaller --onefile virus.py


Result:

malware_test/
└── dist/
    └── virus.exe

3️⃣ Configure Detection Policy

Open:

antivirus/config/policies.py


Ensure this rule exists:

POLICIES = {
    "kill_by_name": ["virus.exe"],
    "vt_detection_limit": 3,
    "memory_limit_mb": 500
}

4️⃣ Test the Detection

Terminal 1 – Antivirus:

cd antivirus
python main.py


Terminal 2 – Fake Malware:

malware_test\dist\virus.exe

✅ Expected Result

virus.exe is detected immediately

Process is killed

Executable is moved to:

antivirus/quarantine/


Log entries are written to:

antivirus/logs/


Example log output:

Killed process PID=12868
Quarantined file: virus.exe

🧠 How This Works (High Level)

Process Monitoring
Uses psutil to continuously enumerate running processes.

Executable Analysis
Locates executable path and computes SHA‑256 hash.

Threat Intelligence (Optional)
Queries VirusTotal for known malicious hashes.

Policy Engine
Applies configurable rules to decide actions.

Automated Response
Terminates processes, quarantines files, logs events.

This mirrors how real endpoint security software operates.

⚠️ Disclaimer

This project is for educational purposes only.
It is not a replacement for commercial antivirus or EDR solutions.
No real malware is included or required.

⭐ Use Case

Cybersecurity learning

Endpoint security fundamentals

EDR concept demonstration

Portfolio / academic projects

If you want, next I can:

Review this README for grading standards

Add screenshots section

Add architecture diagram

Help you write a project description for your CV / portfolio

Just tell me 💪