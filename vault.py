"""
Master Key Vault
Educational project focused on secure key storage.
"""


import sys
import secrets
import pwinput
import os

from crypto_utils import derive_key, encrypt, decrypt
from storage import save_vault, load_vault


def generate_master_password(length: int = 32) -> str:
    return secrets.token_urlsafe(length)


def init_vault():
    if os.path.exists("vault.json"):
        print("Vault already initialized.")
        return

    passphrase = pwinput.pwinput(prompt="Create vault passphrase: ", mask="*")
    confirm = pwinput.pwinput(prompt="Confirm passphrase: ", mask="*")

    if passphrase != confirm:
        print("Passphrases do not match.")
        return

    salt = os.urandom(16)
    key = derive_key(passphrase, salt)

    master_password = generate_master_password()
    encrypted = encrypt(master_password.encode(), key)

    save_vault(salt, encrypted["nonce"], encrypted["ciphertext"])

    print("\n✅ Vault initialized")
    print("⚠️ SAVE THIS MASTER PASSWORD NOW:\n")
    print(master_password)
    print("\n(It will not be shown again without the passphrase)")


def show_master_password():
    try:
        vault = load_vault()
    except FileNotFoundError as e:
        print(e)
        return

    passphrase = pwinput.pwinput(prompt="Vault passphrase: ", mask="*")
    key = derive_key(passphrase, vault["salt"])

    try:
        master = decrypt(vault["ciphertext"], vault["nonce"], key).decode()
        print("\n🔑 Master Password:\n")
        print(master)
    except Exception:
        print("❌ Invalid passphrase")


def main():
    if len(sys.argv) != 2:
        print("Usage: python vault.py [init|show]")
        return

    command = sys.argv[1]

    if command == "init":
        init_vault()
    elif command == "show":
        show_master_password()
    else:
        print("Unknown command")


if __name__ == "__main__":
    main()
