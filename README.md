# AES File & String Cipher 🔐

Your smart translator to encrypt and decrypt files and strings using Python and `PyCryptodome`.

## Why I Built This
While experimenting with symmetric encryption scripts, losing an encryption key—and consequently losing access to the encrypted files—demonstrated firsthand why **key management**, **unique nonces**, and **safe decryption workflows** are just as critical as the encryption algorithm itself. This repository documents the implementation of a clean, reversible encryption and decryption utility for educational purposes.

## Features
- Encrypt and decrypt individual files or entire directories.
- Encrypt and decrypt raw text strings directly from the CLI.
- Built with `PyCryptodome` (`AES-CTR`).

## Setup & Usage
1. Install the required library:
   ```bash
   pip install pycryptodome
