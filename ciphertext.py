def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

# User input
message = input("Enter your message: ")
shift = int(input("Enter shift value: "))

# Choose mode
mode = input("Type 'e' to encrypt or 'd' to decrypt: ").lower()

if mode == 'e':
    encrypted = encrypt(message, shift)
    print("Encrypted message:", encrypted)
elif mode == 'd':
    decrypted = decrypt(message, shift)
    print("Decrypted message:", decrypted)
else:
    print("Invalid mode selected.")
