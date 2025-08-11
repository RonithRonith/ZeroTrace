import sys
from crypto_utils import encrypt_file, decrypt_file

def main():
    while True:
        choice = input("Encrypt (E) / Decrypt (D) / Exit (X): ").lower()
        if choice == 'e':
            file_path = input("Enter file path to encrypt: ")
            password = input("Enter encryption password: ")
            encrypt_file(file_path, password)
        elif choice == 'd':
            file_path = input("Enter encrypted file path: ")
            password = input("Enter decryption password: ")
            decrypt_file(file_path, password)
        elif choice == 'x':
            print("Exiting program.")
            sys.exit()
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
