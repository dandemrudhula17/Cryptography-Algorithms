from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

message = input("Enter message: ").encode()

cipher = PKCS1_OAEP.new(public_key)

encrypted = cipher.encrypt(message)

print("\nEncrypted Message:")
print(encrypted)

decrypt_cipher = PKCS1_OAEP.new(private_key)

decrypted = decrypt_cipher.decrypt(encrypted)

print("\nDecrypted Message:")
print(decrypted.decode())