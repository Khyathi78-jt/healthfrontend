import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend

UPLOAD_DIR = os.getenv('UPLOAD_DIR','/app/uploads')
os.makedirs(UPLOAD_DIR, exist_ok=True)

def encrypt_bytes(key: bytes, data: bytes) -> bytes:
    iv = os.urandom(16)
    padder = padding.PKCS7(128).padder()
    pdata = padder.update(data) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ct = encryptor.update(pdata) + encryptor.finalize()
    return iv + ct

def decrypt_bytes(key: bytes, blob: bytes) -> bytes:
    iv = blob[:16]
    ct = blob[16:]
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    pdata = decryptor.update(ct) + decryptor.finalize()
    from cryptography.hazmat.primitives import padding
    unpadder = padding.PKCS7(128).unpadder()
    return unpadder.update(pdata) + unpadder.finalize()
