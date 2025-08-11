from Crypto.Cipher import AES
import hashlib
from logger_utils import log_activity
from secure_delete import secure_delete
from email_alert import send_email

MAX_ATTEMPTS = 3

def generate_key(password):
    return hashlib.sha256(password.encode()).digest()

def encrypt_file(file_path, password):
    key = generate_key(password)
    cipher = AES.new(key, AES.MODE_EAX)

    with open(file_path, 'rb') as f:
        data = f.read()

    ciphertext, tag = cipher.encrypt_and_digest(data)
    encrypted_file_path = file_path + ".enc"

    with open(encrypted_file_path, 'wb') as f:
        f.write(cipher.nonce + tag + ciphertext)

    secure_delete(file_path)
    print(f"File encrypted: {encrypted_file_path}")
    log_activity("Encryption", encrypted_file_path)
    return encrypted_file_path

def decrypt_file(encrypted_file_path, password, attempts=0):
    if attempts >= MAX_ATTEMPTS:
        print("Maximum password attempts exceeded. File will be deleted and emailed.")
        send_email(encrypted_file_path)
        secure_delete(encrypted_file_path)
        return

    key = generate_key(password)

    with open(encrypted_file_path, 'rb') as f:
        nonce = f.read(16)
        tag = f.read(16)
        ciphertext = f.read()

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    try:
        data = cipher.decrypt_and_verify(ciphertext, tag)
        original_file_path = encrypted_file_path.replace(".enc", "")
        with open(original_file_path, 'wb') as f:
            f.write(data)
        secure_delete(encrypted_file_path)
        print(f"File decrypted: {original_file_path}")
        log_activity("Decryption", original_file_path)
    except ValueError:
        print("Incorrect password. Try again.")
        decrypt_file(encrypted_file_path, input("Enter password: "), attempts + 1)
