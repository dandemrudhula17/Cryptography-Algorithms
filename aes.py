from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

message = input("Enter message: ").encode()

key = get_random_bytes(16)

cipher = AES.new(key, AES.MODE_EAX)

ciphertext, tag = cipher.encrypt_and_digest(message)

print("\nEncrypted Text:")
print(base64.b64encode(ciphertext).decode())

decrypt_cipher = AES.new(key, AES.MODE_EAX, nonce=cipher.nonce)

plaintext = decrypt_cipher.decrypt(ciphertext)

print("\nDecrypted Text:")
print(plaintext.decode())