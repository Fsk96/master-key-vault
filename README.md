\# 🔐 Master Key Vault (Python)



A simple Python CLI tool to \*\*generate and securely store a master password\*\* intended to be used with an \*\*external password manager\*\* (e.g. Bitwarden, KeePass).



This project focuses on \*\*secure key handling\*\*, modern cryptography primitives, and good security practices.



---



\## 🚀 Features



\- Generates a \*\*cryptographically secure master password\*\*

\- Protects the master password using a \*\*user-defined passphrase\*\*

\- Stores data \*\*encrypted locally\*\*

\- Uses:

&nbsp; - PBKDF2 for key derivation

&nbsp; - AES-GCM for authenticated encryption

\- Simple and clear CLI interface



---



\## ⚠️ Important Notes



\- This tool \*\*does NOT replace a full password manager\*\*

\- The generated master password \*\*must be copied and used in an external password manager\*\*

\- If the passphrase is lost, \*\*the master password cannot be recovered\*\*

\- This project is intended for \*\*educational and personal use\*\*



---



\## 🧠 Security Design



\- \*\*Key Derivation:\*\* PBKDF2 (SHA-256)

\- \*\*Encryption:\*\* AES-256-GCM

\- \*\*Randomness:\*\* Python `secrets` and `os.urandom`

\- \*\*No plaintext secrets\*\* are stored

\- Encrypted data is saved locally in a JSON file



---



\## 📦 Project Structure



master-key-vault/

├── vault.py # CLI entry point

├── crypto\_utils.py # Cryptographic utilities

├── storage.py # Local encrypted storage

├── requirements.txt

├── README.md

└── .gitignore



---



\## 🛠️ Installation



\### 1. Clone the repository



git clone https://github.com/Fsk96/master-key-vault.git

cd master-key-vault



2\. Create and activate a virtual environment



python -m venv .venv

.venv\\Scripts\\activate   # Windows



3\. Install dependencies

&nbsp;

pip install -r requirements.txt



▶️ Usage



Initialize the vault

Generates a new master password and stores it encrypted.



python vault.py init

⚠️ The master password is shown only once.

Make sure to save it in your password manager.



Show the master password

Requires the correct passphrase.



python vault.py show



📌 What This Project Demonstrates

Secure password generation



Key derivation functions (KDF)



Authenticated encryption



Separation of concerns



Basic threat modeling



❌ What This Project Does NOT Do

No cloud sync



No password autofill



No recovery mechanism



Not intended for production use





👤 Author

João Fonseca

GitHub: https://github.com/Fsk96















