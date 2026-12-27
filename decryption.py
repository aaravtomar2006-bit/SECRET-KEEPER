import string

secret_key = list(input("Enter the secret code : "))

codes = " " + string.ascii_letters + string.digits + string.punctuation
codes = list(codes)

def decrypt():
    encrypted_message = input("Enter the message to decrypt: ")
    decrypted_message = ""
    for char in encrypted_message:
        if char in secret_key:
            index = secret_key.index(char)
            decrypted_message += codes[index]
        else:
            decrypted_message += char
    print("Decrypted message:", decrypted_message)

def main():
    print("🌟🌟🌟🌟🌟🌟🌟🌟🌟WELCOME TO THE DECRYPTION PROGRAM🌟🌟🌟🌟🌟🌟🌟🌟🌟")
    decrypt()
    print("\n\n🌟🌟🌟Thank you for using the program. Goodbye!🌟🌟🌟")

if __name__ == '__main__':
    main()