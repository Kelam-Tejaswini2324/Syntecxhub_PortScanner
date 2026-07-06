# 🔐 Syntecxhub TCP Port Scanner

A professional multithreaded TCP Port Scanner built using Python. This tool scans TCP ports on a target host, detects open ports, resolves hostnames to IP addresses, and saves scan results automatically.

---

## 📌 Features

- ✅ TCP Port Scanning
- ✅ Scan a Single Host
- ✅ Custom Port Range
- ✅ Multi-threading for Faster Scanning
- ✅ Hostname to IP Resolution
- ✅ Command-Line Arguments
- ✅ Colored Terminal Output
- ✅ Automatic Result Logging
- ✅ Scan Summary
- ✅ Exception Handling

---

## 🛠 Technologies Used

- Python 3
- Socket Programming
- Threading
- Argparse
- Colorama

---

## 📂 Project Structure

```
Syntecxhub_PortScanner/
│
├── port_scanner.py
├── requirements.txt
├── README.md
├── results.txt
├── .gitignore
├── LICENSE
└── screenshots/
```

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Syntecxhub_PortScanner.git
```

Go to the project folder:

```bash
cd Syntecxhub_PortScanner
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶ Usage

```bash
python port_scanner.py -t scanme.nmap.org -s 20 -e 100
```

Example:

```bash
python port_scanner.py -t google.com -s 1 -e 100
```

---

## 📸 Example Output

```
============================================================
        SYNTECXHUB TCP PORT SCANNER
============================================================

Target Domain : scanme.nmap.org
Resolved IP   : 45.33.32.156

[+] Port 22 OPEN
[+] Port 53 OPEN

============================================================
SCAN SUMMARY
============================================================

Open Port : 22
Open Port : 53

Total Open Ports : 2
Time Taken : 1.04 seconds
```

---

## 📄 Output File

The scan results are automatically saved in:

```
results.txt
```

---

## 📚 Learning Outcomes

Through this project, I learned:

- Socket Programming
- TCP Networking
- Python Multithreading
- Hostname Resolution
- Exception Handling
- Command-Line Argument Parsing
- File Handling

---

## 🚀 Future Improvements

- Banner Grabbing
- Service Detection
- CSV Export
- Progress Bar
- UDP Port Scanning
- GUI Version

---

## 👩‍💻 Author

**Kelam Tejaswini**

Cyber Security Intern at Syntecxhub

---

## 📜 License

This project is licensed under the MIT License.

## Usage

```bash
python3 main.py
```
