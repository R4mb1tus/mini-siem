# 🛡 Python Mini SIEM

## A Student-Built Security Monitoring Project

------------------------------------------------------------------------

## 👋 About This Project

I built this project as part of my learning journey in cybersecurity and
defensive engineering.

Instead of only studying how SIEM platforms work in theory, I wanted to
understand what actually happens behind the scenes --- how logs are
parsed, how events are correlated, and how alerts are triggered.

So I designed and implemented a small SIEM-like detection engine from
scratch in Python.

This project focuses on detecting brute-force login attempts using
time-window correlation and threshold-based logic.

It is not meant to compete with enterprise tools --- it's meant to
demonstrate that I understand how they work internally.

------------------------------------------------------------------------

## 🎯 What Problem Does It Solve?

Brute-force attacks generate multiple failed login attempts in a short
period of time.

This project:

-   Parses authentication logs
-   Extracts timestamps and IP addresses
-   Groups failed attempts per IP
-   Correlates events within a configurable time window
-   Triggers alerts when a threshold is exceeded
-   Logs incidents and optionally exports structured JSON reports

In simple terms: it simulates how a SOC detection rule works.

------------------------------------------------------------------------

## 🏗 Project Structure

mini-siem/
├── mini_siem.py        # CLI entry point
├── sample_logs.txt     # Test log file
├── alerts.log          # Generated alerts
├── report.json         # JSON export (optional)
└── siem/
    ├── __init__.py
    ├── parser.py       # Log parsing (regex extraction)
    ├── detector.py     # Correlation & detection logic
    └── reporter.py     # Alert logging & JSON export

------------------------------------------------------------------------

## 🧠 Technical Concepts Practiced

-   Regular expressions for log parsing
-   Time-based event correlation
-   Threshold-based detection logic
-   Modular Python architecture
-   CLI development with argparse
-   Logging best practices
-   JSON serialization for incident reporting

This project helped me connect programming with real defensive security
use cases.

------------------------------------------------------------------------

## ▶️ How to Run

Basic execution:

python mini_siem.py sample_logs.txt

Advanced execution:

python mini_siem.py sample_logs.txt --threshold 5 --window 10 --export

------------------------------------------------------------------------

## 📝 Expected Log Format

YYYY-MM-DD HH:MM:SS FAILED LOGIN from IP_ADDRESS

Example:

2026-02-24 10:00:00 FAILED LOGIN from 192.168.1.15

------------------------------------------------------------------------

## ⚙️ Design Decisions

-   I used regex to simulate real-world log parsing instead of hardcoded
    splits.
-   I grouped events by IP to mimic how SIEM correlation rules operate.
-   The time-window logic was implemented manually to better understand
    detection mechanics.
-   JSON export was added to simulate structured incident reporting
    workflows.

------------------------------------------------------------------------

## 🚧 Limitations

-   Only detects one attack pattern (failed login brute-force).
-   Processes static log files (not real-time streaming).
-   No enrichment or threat intelligence integration.
-   No severity scoring system.

These are intentional simplifications for learning purposes.

------------------------------------------------------------------------

## 📈 Future Improvements

-   Add multiple detection rules
-   Implement real-time log monitoring
-   Add unit testing with pytest
-   Containerize with Docker
-   Build a small dashboard to visualize alerts
-   Add enrichment logic (e.g., suspicious IP scoring)

------------------------------------------------------------------------

## 💼 Why This Project Matters 

This project demonstrates:

-   Hands-on learning initiative
-   Understanding of detection engineering fundamentals
-   Ability to translate security concepts into working code
-   Structured thinking in system design
-   Clean modular implementation

I'm currently a Systems Engineering student focusing on cybersecurity
and Blue Team development, and this project represents part of my
practical growth in that direction.

------------------------------------------------------------------------

## 👨‍💻 Author

Andres Ramos\
Systems Engineering Student\
Cybersecurity Enthusiast \
