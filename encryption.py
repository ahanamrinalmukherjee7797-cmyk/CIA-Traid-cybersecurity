from cryptography.fernet import Fernet

key = Fernet.generate_key()

cipher = Fernet(key)

message = input("Enter message to encrypt: ").encode()

encrypted = cipher.encrypt(message)

print("\nEncrypted message:")
print(encrypted.decode())

decrypted = cipher.decrypt(encrypted)

print("\nDecrypted message:")
print(decrypted.decode())

print("\nEncryption and decryption successful!")
