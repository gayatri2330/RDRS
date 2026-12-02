# RDRS – Ransomware Detection and Response System

## Overview

RDRS (Ransomware Detection and Response System) is a Python-based cybersecurity project designed to monitor file and process activities, detect suspicious behaviour, calculate threat risk scores, and manage security incidents.

The system provides automated monitoring, threat detection, alert generation, incident management, simulated quarantine, and a web-based security dashboard.

## Dashboard Preview

![RDRS Security Dashboard](screenshots/dashboard.png)

## Features

- **File Monitoring:** Monitors file activities using Watchdog.
- **Process Monitoring:** Collects running process information, CPU usage, and memory usage.
- **Rapid File Change Detection:** Detects unusually frequent file modifications.
- **Mass Rename Detection:** Identifies suspicious bulk file renaming.
- **High Entropy Detection:** Identifies files with potentially suspicious high-entropy content.
- **CPU Spike Detection:** Monitors unusually high process CPU usage.
- **Threat Scoring:** Calculates a risk score based on detected activities.
- **Alert Management:** Generates security alerts.
- **Incident Management:** Creates, tracks, and closes security incidents.
- **Simulated Quarantine:** Copies suspicious files to a separate folder without modifying the original.
- **Security Reports:** Exports security information in JSON format.
- **Web Dashboard:** Displays alerts, incidents, and system statistics.

## Technologies Used

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Watchdog
- Psutil
- PyYAML
- HTML
- JavaScript
- Uvicorn

## System Architecture

```text
        File Monitoring
               |
        Process Monitoring
               |
        Detection Engine
               |
        Threat Scoring
               |
        Alert Generation
               |
        Incident Management
               |
       Response Management
               |
       Simulated Quarantine
               |
        Security Reports
               |
         Web Dashboard
```

## Threat Detection and Risk Scoring

The system uses the following threat scoring configuration:

| Detection | Risk Score |
|---|---:|
| Rapid File Changes | 40 |
| Mass File Renaming | 30 |
| High File Entropy | 25 |
| CPU Spike | 15 |
| Unknown Process | 10 (configured) |

The total risk score is capped at 100.

The system uses risk levels to classify detected activities:

- LOW
- MEDIUM
- HIGH

Alerts and incidents are generated when the risk score reaches 40 or above.

## Project Structure

```text
RDRS/
│
├── app/
│   ├── api/
│   │   └── main.py
│   │
│   ├── core/
│   │   ├── config_loader.py
│   │   ├── database.py
│   │   ├── detection_engine.py
│   │   ├── entropy.py
│   │   ├── file_monitor.py
│   │   ├── incident_manager.py
│   │   ├── logger_config.py
│   │   ├── models.py
│   │   ├── process_monitor.py
│   │   ├── report_manager.py
│   │   └── response_manager.py
│   │
│   ├── static/
│   │   └── dashboard.html
│   │
│   └── main.py
│
├── tests/
│   ├── test_entropy.py
│   └── test_setup.py
│
├── config.yaml
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/gayatri2330/RDRS.git
```

### 2. Open the project folder

```bash
cd RDRS
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m app.main
```

## Access the Dashboard

After starting the application, open:

http://127.0.0.1:8000/dashboard

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API welcome page |
| `/health` | Checks system health |
| `/alerts` | Retrieves security alerts |
| `/incidents` | Retrieves security incidents |
| `/stats` | Displays system statistics |
| `/dashboard` | Opens the security dashboard |
| `/detect` | Triggers detection manually |
| `/docs` | Opens interactive API documentation |

## Testing and Results

The system was tested using simulated file activities and process information.

A combined detection test produced:

- Rapid File Changes: 40
- Mass Rename: 30
- High Entropy: 25
- CPU Spike: 0
- **Total Risk Score: 95/100**
- **Risk Level: HIGH**

The high-risk response was triggered, and the suspicious test file was copied into the simulated quarantine folder.

The SHA-256 hashes of the original and copied files were verified to match.

## Important Note

This project is developed for educational and cybersecurity research purposes.

The quarantine feature operates in **simulation mode**. It copies suspicious files to a separate folder and does not delete, encrypt, or modify the original files.

The system is a prototype and is not intended to replace professional endpoint detection and response software.

## Future Enhancements

- Machine learning-based ransomware detection.
- Unknown process behaviour analysis.
- Email or notification-based security alerts.
- Advanced behavioural analysis.
- Improved threat intelligence integration.
- Real-time security analytics.

## Author

**Gayatri Deepak Gode**

GitHub: [@gayatri2330](https://github.com/gayatri2330)

---

*Developed as a Python-based cybersecurity project.*