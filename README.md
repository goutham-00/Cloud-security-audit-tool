# 🛡️ Cloud Security Audit Tool

A lightweight Python-based security auditing tool that performs reconnaissance and basic vulnerability checks on websites and cloud-hosted services.

Built to automate initial security assessments for websites, APIs, and cloud servers.

[Python](https://img.shields.io/badge/Python-3.10%2B-blue)
[License](https://img.shields.io/badge/License-MIT-green)
[Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-lightgrey)
[Status](https://img.shields.io/badge/Status-Active-success)

---

## 📋 Overview

Manual security checks are slow and repetitive. This tool automates the first phase of a security audit:

1. DNS Resolution & IP Discovery
2. SSL / TLS & HTTPS Validation
3. Open Port Enumeration for Commonly Exploited Services

It is designed for developers, system administrators, and security analysts to quickly validate the public attack surface of a domain.

> **Disclaimer:** This tool is for authorized security auditing and educational purposes only. Do not scan targets you do not own or do not have permission to test.

---

## ✨ Features

| Feature | Description |
| :--- | :--- |
| **IP Address Resolution** | Resolves domain to IP using DNS lookup |
| **HTTPS / SSL Verification** | Validates SSL certificate presence and HTTPS enforcement |
| **Port Scanning** | Scans high-risk ports: 21, 22, 80, 443, 3306, 8080 |
| **Fast & Lightweight** | Zero external dependencies, uses only Python standard library |
| **Clean CLI Output** | Clear [+] formatted audit report for quick analysis |

---

## 🛠️ Tech Stack

* **Language:** Python 3.10+
* **Core Modules:** `socket`, `ssl`, `sys`
* **Networking:** DNS Resolution, TCP Socket Connect, SSL Handshake
* **Concepts:** Network Security, Reconnaissance, Cloud Security Basics

---

## 🚀 Installation

~~~bash
git clone https://github.com/goutham-00/Cloud-security-audit-tool.git
cd Cloud-security-audit-tool
~~~

No external packages required. Works with Python standard library.

## 💻 Usage

~~~bash
python3 audit.py
~~~

**Example:**

~~~text
Enter website: google.com

[+] Scanning: google.com
[+] IP Found: 142.250.192.46
[+] HTTPS: SECURE - SSL OK
[+] Port 80  : OPEN
[+] Port 443 : OPEN
[+] Port 21  : CLOSED
[+] Port 22  : CLOSED
[+] Port 3306: CLOSED
[+] Audit Completed
~~~

### How to Interpret Results

* **Port 21 (FTP) OPEN:** High Risk - Credentials transmitted in plaintext.
* **Port 22 (SSH) OPEN:** Review - Ensure key-based auth and firewall rules.
* **Port 3306 (MySQL) OPEN:** Critical - Database should never be public.
* **Port 80 OPEN / 443 CLOSED:** Warning - Traffic is not encrypted.

---

## 📁 Project Structure

~~~text
Cloud-security-audit-tool/
├── audit.py          # Main auditing engine
├── README.md         # Project documentation
├── LICENSE           # MIT License
└── .gitignore
~~~

---

## 🗺️ Roadmap

* [ ] Add SSL Certificate Expiry Date Check
* [ ] Add HTTP Security Headers Analysis (CSP, HSTS, X-Frame-Options)
* [ ] Add Subdomain Enumeration
* [ ] Export Report to JSON / PDF
* [ ] Add Full Port Range Scan (1-1024)

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to fork the repo and submit a pull request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Goutham**
Cloud Security | Python | Networking
GitHub: https://github.com/goutham-00
