# main.py
# Caesar Cipher Encryption and Decryption Program

def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            # Keep case (upper/lower)
            base = ord('A') if char.isupper() else ord('a')
            # Shift character within 0–25 then back to letter
            offset = (ord(char) - base + shift) % 26
            result += chr(base + offset)
        else:
            # Keep spaces, numbers, punctuation unchanged
            result += char
    return result


def caesar_decrypt(text, shift):
    # Decryption is just encryption with negative shift
    return caesar_encrypt(text, -shift)


def main():
    print("===== Caesar Cipher Program =====")
    print("This program can encrypt and decrypt text using the Caesar Cipher.\n")

    while True:
        print("Choose an option:")
        print("1. Encrypt text")
        print("2. Decrypt text")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            message = input("Enter the message to ENCRYPT: ")
            while True:
                shift_input = input("Enter shift value (integer, e.g., 3): ").strip()
                if shift_input.lstrip('-').isdigit():
                    shift = int(shift_input)
                    break
                else:
                    print("Please enter a valid integer for the shift.")

            encrypted = caesar_encrypt(message, shift)
            print(f"\nEncrypted message: {encrypted}\n")

        elif choice == "2":
            message = input("Enter the message to DECRYPT: ")
            while True:
                shift_input = input("Enter shift value used during encryption (integer, e.g., 3): ").strip()
                if shift_input.lstrip('-').isdigit():
                    shift = int(shift_input)
                    break
                else:
                    print("Please enter a valid integer for the shift.")

            decrypted = caesar_decrypt(message, shift)
            print(f"\nDecrypted message: {decrypted}\n")

        elif choice == "3":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
