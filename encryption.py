import random
import string

chars = " " + string.ascii_letters + string.digits + string.punctuation
chars = list(chars)
key = chars.copy()
random.shuffle(key)


plain_text= input("Enter the word you want to encrypt: ")
cipher_text = ""

for char in plain_text:
    index= chars.index(char)
    cipher_text = cipher_text + key[index]

print(f"Your encrypted text is: {cipher_text}")

cipher_text= input("Enter the word you want to decrypt: ")
plain_text = ""

for char in cipher_text:
    index = key.index(char)
    plain_text = plain_text + chars[index]

print(f"Your decrypted text is: {plain_text}")