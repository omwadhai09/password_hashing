import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

password = input("Enter a password to hash: ")
hashed = hash_password(password)

print("\n Hashed Password (SHA-256):")
print(hashed)

attempt = input("\nTry entering a password to check: ")

if hash_password(attempt) == hashed:
    print("Password match!")
else:
    print("Incorrect password.")
