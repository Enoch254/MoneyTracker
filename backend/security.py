import os
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import pyotp

class SecurityManager:
    def __init__(self, master_password: str = "default_dev_password"):
        """
        In a real app, master_password would be input by the user at runtime.
        For this prototype, we use a derived key from a constant or input.
        """
        self.key = self._derive_key(master_password)
        self.cipher = Fernet(self.key)

    def _derive_key(self, password: str) -> bytes:
        """Derive a URL-safe base64-encoded 32-byte key."""
        salt = b'static_salt_for_demo' # In prod, store a random salt per user
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
        )
        return base64.urlsafe_b64encode(kdf.derive(password.encode()))

    def encrypt_data(self, data: str) -> str:
        """Encrypts a string."""
        if not data: return ""
        return self.cipher.encrypt(data.encode()).decode()

    def decrypt_data(self, token: str) -> str:
        """Decrypts a string."""
        if not token: return ""
        try:
            return self.cipher.decrypt(token.encode()).decode()
        except Exception:
            return "[Decryption Failed]"

    def generate_2fa_secret(self):
        """Generates a random base32 secret for 2FA."""
        return pyotp.random_base32()

    def verify_2fa(self, secret: str, code: str) -> bool:
        """Verifies a TOTP code."""
        totp = pyotp.TOTP(secret)
        return totp.verify(code)

    def get_2fa_uri(self, secret: str, user_email: str):
        """Returns the provisioning URI for QR codes."""
        return pyotp.totp.TOTP(secret).provisioning_uri(name=user_email, issuer_name="SecureMoneyTracker")
