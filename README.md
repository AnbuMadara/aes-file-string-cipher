# AES File & String Cipher 🔐

A Python command-line utility built with `PyCryptodome` to encrypt and decrypt individual files and text strings using symmetric AES-CTR encryption.

## Why I Built This
While experimenting with symmetric encryption scripts, losing an encryption key—and consequently losing access to the encrypted files—demonstrated firsthand why **key management**, **unique nonces**, and **safe decryption workflows** are just as critical as the encryption algorithm itself. This repository documents a clean, linear implementation of an encryption/decryption CLI tool built to practice file stream manipulation (`r+b`) and hex encoding.

## Features
- **File Encryption & Decryption:** Performs in-place 16-byte chunk encryption and decryption on target files.
- **String Encryption & Decryption:** Encrypts raw UTF-8 strings into hex-encoded ciphertext and reverses them back to plaintext.
- **Built with `PyCryptodome`:** Uses `AES.MODE_CTR` with a 128-bit counter.

## Setup & Usage
1. Install the required dependency:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the tool:
   ```bash
   python cipher.py
   ```
3. Follow the interactive prompts to choose `file` or `string`, then `encrypt` or `decrypt`.

## Security Notes (Educational Scope)
This script is designed strictly for learning symmetric cipher mechanics:
- **Hardcoded Key & Static Counter:** The current implementation uses a static key and default counter initialization for demonstration. In production environments, keys should be loaded from secure environment variables or vaults, and a unique cryptographic `nonce` must be generated per encryption operation.
- **Backup First:** Because file operations modify data in-place, always test on isolated dummy files.
