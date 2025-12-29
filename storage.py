import json
import base64
from pathlib import Path

VAULT_FILE = Path("vault.json")


def save_vault(salt: bytes, nonce: bytes, ciphertext: bytes) -> None:
    data = {
        "salt": base64.b64encode(salt).decode(),
        "nonce": base64.b64encode(nonce).decode(),
        "ciphertext": base64.b64encode(ciphertext).decode(),
    }
    VAULT_FILE.write_text(json.dumps(data, indent=2))


def load_vault() -> dict:
    if not VAULT_FILE.exists():
        raise FileNotFoundError("Vault not initialized")

    data = json.loads(VAULT_FILE.read_text())
    return {
        "salt": base64.b64decode(data["salt"]),
        "nonce": base64.b64decode(data["nonce"]),
        "ciphertext": base64.b64decode(data["ciphertext"]),
    }
