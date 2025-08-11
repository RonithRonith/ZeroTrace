import os
from logger_utils import log_activity

def secure_delete(file_path):
    try:
        with open(file_path, 'wb') as f:
            f.write(os.urandom(1024))
        os.remove(file_path)
        log_activity("Deletion", file_path)
        print(f"File securely deleted: {file_path}")
    except FileNotFoundError:
        print("File not found.")
