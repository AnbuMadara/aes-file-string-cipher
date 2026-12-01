import Crypto
from Crypto import Random
from Crypto.Cipher import AES
from Crypto.Util import Counter
import os
import os.path 

key = b'\xd1\xe1r&eD+\xcc\xec\xf5\xb2^\xb6:SM'
mode = AES.MODE_CTR
counter = Counter.new(128)
c = AES.new(key, mode, counter=counter)

choice = input("choose to encrypt a file or a string: ").strip().lower()

if choice == "file":
    file_path = input("Enter the file path: ").strip()
    action = input("encrypt or decrypt: ").strip().lower()

    if not os.path.isfile(file_path):
        print("Error: File not found!")
    elif action == "encrypt":
        with open(file_path, 'r+b') as f:
            plaintxt = f.read(16)
            while plaintxt:
                f.seek(-len(plaintxt), 1)
                f.write(c.encrypt(plaintxt))  
                plaintxt = f.read(16)
        print("File encrypted successfully!")

    elif action == "decrypt":
        with open(file_path, 'r+b') as f:
            plaintxt = f.read(16)
            while plaintxt:
                f.seek(-len(plaintxt), 1)
                f.write(c.decrypt(plaintxt))  
                plaintxt = f.read(16)
        print("File decrypted successfully!")

else:
    action = input("encrypt or decrypt: ").strip().lower()
    if action == "encrypt":
        word = input("enter the word to encrypt: ")
        encrypted_word = c.encrypt(word.encode('utf-8'))
        print(encrypted_word.hex())
    elif action == "decrypt":
        word = input("enter the hex to decrypt: ").strip()
        decrypted_word = c.decrypt(bytes.fromhex(word))
        print(decrypted_word.decode('utf-8'))
