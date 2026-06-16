def caesar_cipher(text, shift, mode):
    result = ""

    for char in text:
        if char.isalpha():
            # Handle uppercase and lowercase letters
            start = ord('A') if char.isupper() else ord('a')

            if mode == "encrypt":
                new_char = chr((ord(char) - start + shift) % 26 + start)
            elif mode == "decrypt":
                new_char = chr((ord(char) - start - shift) % 26 + start)

            result += new_char
        else:
            # Keep spaces, numbers, and symbols unchanged
            result += char

    return result


# User Input
message = input("Enter the message: ")
shift = int(input("Enter the shift value: "))

choice = input("Type 'encrypt' or 'decrypt': ").lower()

if choice in ["encrypt", "decrypt"]:
    output = caesar_cipher(message, shift, choice)
    print(f"\nResult: {output}")
else:
    print("Invalid choice! Please enter 'encrypt' or 'decrypt'.")