import string
import os
import random

codes = " " + string.ascii_letters + string.digits + string.punctuation
codes = list(codes)

KEY_FILE = os.path.join(os.path.dirname(__file__), "key.txt")
if os.path.exists(KEY_FILE):
    with open(KEY_FILE) as f:
        key = list(f.read())
else:
    key = codes.copy()
    random.shuffle(key)
    with open(KEY_FILE, "w") as f:
        f.write("".join(key))

def encrypt():
    message = input("Enter the message to encrypt: ")
    encrypted_message = ""
    for char in message:
        if char in codes:
            index = codes.index(char)
            encrypted_message += key[index]
        else:
            encrypted_message += char
    print("Encrypted message:", encrypted_message)


def main():
    print("🌟🌟🌟🌟🌟🌟🌟🌟🌟WELCOME TO THE ENCRYPTION AND DECRYPTION PROGRAM🌟🌟🌟🌟🌟🌟🌟🌟🌟")
    encrypt()
    print("\n\n🌟🌟🌟Thank you for using the program. Goodbye!🌟🌟🌟")

if __name__ == '__main__':
    main()
