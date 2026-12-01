import os
import hashlib

print("=" * 45)
print("       SHIELDNET CYBERSECURITY TOOL")
print("=" * 45)

def check_file_integrity(filename):
    if not os.path.exists(filename):
        print("File does not exist!")
        return

    sha256_hash = hashlib.sha256()

    with open(filename, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)

    print("File:", filename)
    print("SHA-256:", sha256_hash.hexdigest())
    print("Integrity check completed.")

def file_permissions(filename):
    if os.path.exists(filename):
        permissions = oct(os.stat(filename).st_mode)[-3:]
        print("File:", filename)
        print("Permissions:", permissions)
    else:
        print("File not found!")

filename = input("Enter filename to check: ")

check_file_integrity(filename)
file_permissions(filename)
