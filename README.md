
# SECRET-KEEPER

A simple Python-based message encryption and decryption
program using a randomized substitution cipher.

## About the Project

SECRET-KEEPER is a beginner-friendly Python project
that encrypts and decrypts text messages using a
randomly shuffled character mapping.

The project uses two separate Python scripts:
- `encryption.py` - Encrypts the original message.
- `decryption.py` - Recovers the original message
  using the same secret key.

## Features

- Randomized character substitution.
- Separate encryption and decryption scripts.
- Persistent encryption key stored locally.
- Supports letters, numbers, spaces and punctuation.
- Handles characters outside the supported character set
  by leaving them unchanged.

## Project Structure

SECRET-KEEPER/
|
|-- encryption.py
|-- decryption.py
|-- README.md
|-- .gitignore
|-- .editorconfig
|-- LICENSE

## Requirements

- Python 3
- No external Python libraries required.

## Installation

Clone the repository:

    git clone https://github.com/aaravtomar2006-bit/SECRET-KEEPER.git

Navigate into the project:

    cd SECRET-KEEPER

(Optional) Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

## Usage

### 1. Encryption

Run:

    python encryption.py

Enter the message you want to encrypt.

The program generates a randomized key and saves
it in `key.txt` on its first run.

Keep this file safe.

### 2. Decryption

Run:

    python decryption.py

Enter the secret key from `key.txt` when prompted.

Then enter the encrypted message.

The original message will be displayed.

## How It Works

The program creates a character set containing
letters, digits, spaces and punctuation.

A shuffled copy of this character set acts as
the encryption key.

Encryption replaces each supported character
with its corresponding character in the shuffled key.

Decryption reverses this mapping using the same key.

## Important Security Notice

This project implements a basic substitution cipher
for educational purposes.

It is NOT suitable for protecting passwords,
personal information or sensitive data.

The cipher is vulnerable to frequency analysis
and other cryptographic attacks.

Never upload your actual `key.txt` file to GitHub.

## Concepts Practised

- Python strings
- Lists and indexing
- Functions
- Random module
- File handling
- Conditional statements
- Character mapping
- Program structure

## Future Improvements

- Automatically load the key during decryption.
- Add file-based message encryption.
- Improve input validation.
- Introduce a command-line interface.
- Explore modern authenticated encryption.

## Author

Aarav Tomar

GitHub: https://github.com/aaravtomar2006-bit
