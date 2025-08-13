# 🛡️ Zero Trace: A Self-Destructing Encrypted File System

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub last commit](https://img.shields.io/github/last-commit/RonithRonith/Zero-Trace?style=for-the-badge)

**Zero Trace** is a Python-based security tool that provides multi-layered protection for sensitive files. It encrypts data using **AES**, securely erases the original file, and implements a fail-safe mechanism that self-destructs the encrypted file and alerts an administrator after three incorrect password attempts.

---

### ▶️ **Project Demo**

**Action Needed:** Add a GIF or screenshots showing the GUI in action. Show the process of selecting a file, encrypting it, and then attempting to decrypt it (both successfully and unsuccessfully to trigger the alert).

![GUI Demo](YOUR_GUI_DEMO_LINK_HERE.gif)

---

### 🎯 **Problem Statement**

[cite_start]In high-risk environments, sensitive data is vulnerable not only to theft but also to forensic recovery after deletion. [cite: 19] [cite_start]Traditional file protection is often not enough. [cite: 19] [cite_start]An adversary who gains access to a system can attempt to brute-force encrypted files or recover insecurely deleted originals. [cite: 19] [cite_start]Zero Trace is designed to counter these threats by making data unreadable through strong encryption and permanently unrecoverable after deletion or repeated failed access attempts. [cite: 20, 22, 23]

### ✨ **Core Features**

* [cite_start]**AES-256 Encryption:** Utilizes industry-standard AES encryption in EAX mode to ensure both confidentiality and data integrity. [cite: 21, 33, 51] [cite_start]Passwords are securely hashed with SHA-256 to derive the encryption key. [cite: 35, 54]
* [cite_start]**Secure File Erasure:** Overwrites files with random bytes before deletion, preventing recovery by forensic tools. [cite: 22, 37, 66]
* [cite_start]**Fail-Safe Self-Destruct:** After three failed decryption attempts, the system automatically triggers a secure deletion of the encrypted file. [cite: 23, 48]
* [cite_start]**Email Alert System:** Simultaneously sends the (still-encrypted) file to a designated admin email as an audit trail and recovery option upon triggering the fail-safe. [cite: 23, 40, 87, 88]
* [cite_start]**Modern GUI:** Built with **CustomTkinter**, providing a sleek, user-friendly dark-mode interface for all operations. [cite: 28, 45, 98]
* [cite_start]**Activity Logging:** Records every critical action (encrypt, decrypt, delete, email) to a structured `activity_log.json` file for comprehensive auditing. [cite: 43, 77]


---

### ⚙️ **System Architecture**

[cite_start]The system is built on a modular design, separating core functions for maintainability and clarity. [cite: 31]

1.  [cite_start]**Crypto Engine (`crypto_utils.py`):** The core module for all AES encryption and decryption operations. [cite: 32, 50]
2.  [cite_start]**Secure File Eraser (`secure_delete.py`):** Handles the permanent deletion of files. [cite: 36]
3.  [cite_start]**Alert Module (`email_alert.py`):** Manages the email notification system via Gmail SMTP. [cite: 39]
4.  [cite_start]**Logger Module (`logger_utils.py`):** Responsible for tracking and recording all system events. [cite: 42]
5.  [cite_start]**User Interface (`ac_gui_customtkinter_fixed.py`):** The front-end control panel for the user. [cite: 44]


---

### 🚀 **How to Run Locally**

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YourUsername/Zero-Trace.git](https://github.com/YourUsername/Zero-Trace.git)
    cd Zero-Trace
    ```

2.  **Install the required dependencies:**
    *(**Note:** A `requirements.txt` file is needed. You can create one by running `pip freeze > requirements.txt` in your local project terminal.)*
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configure Email Settings:**
    [cite_start]Inside `email_alert.py`, set up your sender email, receiver email, and an App Password for the sender's Gmail account. [cite: 91]

4.  **Launch the application:**
    ```bash
    python ac_gui_customtkinter_fixed.py
    ```

---

### 📄 **License**

This project is licensed under the MIT License.
