
# PyForensic Scanner

## Description

PyForensic Scanner is a forensic analysis tool developed in Python that collects information and digital artifacts from a Windows system as part of a digital investigation.

The application provides a graphical interface to select different elements to analyze, generate an analysis report, and export it in PDF format.

---

## Objectives

* Automate information collection on a Windows system.  
* Facilitate an initial forensic analysis of a machine.  
* Centralize analysis results into a usable report.  
* Apply artifact collection techniques used in cybersecurity.  

---

## Features

### System Analysis

**Active Processes**

* List of running processes.  
* Display of PID and process names.  

**Windows Users**

* Collection of user profiles present on the machine.  

**Windows Registry**

* Analysis of startup keys:  
  * Run  
  * RunOnce  

---

### Windows Artifacts Analysis

**Prefetch**

* Collection of files in the Windows Prefetch folder.  

**Windows Logs**

* Analysis of Windows system log files (`.evtx`).  

**Shellbags**

* Collection of traces related to Windows folder exploration.  

**JumpLists**

* Analysis of shortcuts and recent usage traces.  

**Recent Files**

* Collection of recently opened files.  

---

### Browser Analysis

Browsing history analysis for:

* Google Chrome  
* Microsoft Edge  

Collected information:

* Visited URLs  
* Page titles  

---

### Network Analysis

* Identification of active network connections.  
* Mapping connections to corresponding processes.  

---

## Report Generation

The application allows:

* Automatic generation of an analysis report.  
* Calculation of a SHA-256 hash of the report.  
* Export of the report in PDF format.  

---

## Technologies Used

* Python 3  
* Tkinter (GUI)  
* psutil (system and network information)  
* WinReg (Windows registry analysis)  
* SQLite (browser history reading)  
* ReportLab (PDF generation)  

---

## Installation

### Prerequisites

* Python 3.x  
* Windows system  

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Execution

The application requires administrator privileges.

Run the application:

```bash
python main.py
```

---

## Project Structure

```
PyForensic-Scanner/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Current Limitations

* The tool is primarily designed for Windows systems.  
* Some analyses require administrator privileges.  
* The application performs information collection and does not replace a professional forensic suite.  

---

## Authors

Developed by:  

* OUEDRAOGO Dorcas  

Version: 1.1  
Date: June 2025  

---

## License

Project developed in a learning and experimentation context in cybersecurity.  

---
