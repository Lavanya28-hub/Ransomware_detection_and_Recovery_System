import os
import time
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad

# -------------------------------
# Encryption function
# -------------------------------
def encrypt_file(file_path, key):
    with open(file_path, "rb") as f:
        data = f.read()

    cipher = AES.new(key, AES.MODE_CBC)
    ciphertext = cipher.encrypt(pad(data, AES.block_size))

    with open(file_path + ".enc", "wb") as f:
        f.write(cipher.iv + ciphertext)

    os.remove(file_path)


# -------------------------------
# MAIN
# -------------------------------
def encrypt_folder(folder_path):
    # Generate AES-256 key
    key = get_random_bytes(32)

    # ---- STORE KEY IN PROJECT ROOT (NOT ENCRYPTED FOLDER) ----
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    key_file_path = os.path.join(project_root, "aes_key_generator.txt")

    with open(key_file_path, "a") as f:
        f.write(key.hex() + "\n")

    print(f"[+] AES key appended to: {key_file_path}")

    # Encrypt files
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".enc"):
                continue

            full_path = os.path.join(root, file)
            encrypt_file(full_path, key)

    print("[+] Folder encryption completed")
    print("[!] KEEP THIS PROCESS RUNNING — AES KEY IS IN RAM")

    # Keep key in RAM for memory dump
    time.sleep(300)


if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Usage: python encryptor.py <folder_path>")
        exit(1)

    encrypt_folder(sys.argv[1])
