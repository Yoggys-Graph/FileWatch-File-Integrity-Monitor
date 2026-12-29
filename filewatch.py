import hashlib
import os

FOLDER = "test_folder"

SAMPLE_FILES = {
    "config.txt": "server=192.168.1.10\nport=443\ndebug=false\n",
    "users.txt": "admin\nanalyst\nintern\n",
    "network_notes.txt": "Gateway: 192.168.1.1\nDNS: 8.8.8.8\n",
    "server_log.txt": "Login success: admin\nLogin failed: unknown\n",
    "policy.txt": "Passwords must be 15+ characters.\nMFA required.\n",
}

def setup_files():
    os.makedirs(FOLDER, exist_ok=True)
    for name, content in SAMPLE_FILES.items():
        path = os.path.join(FOLDER, name)
        if not os.path.exists(path):
            with open(path, "w") as file:
                file.write(content)

def hash_file(path, algorithm="sha256"):
    hasher = hashlib.new(algorithm)
    try:
        with open(path, "rb") as file:
            while chunk := file.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"ERROR: Could not read {path}: {error}")
        return None

setup_files()

for algorithm in ("sha256", "sha1"):
    print(f"\nAlgorithm: {algorithm.upper()}")
    for name in sorted(os.listdir(FOLDER)):
        path = os.path.join(FOLDER, name)
        if os.path.isfile(path):
            print(f"{name}: {hash_file(path, algorithm)}")

print("\nMissing file test:")
hash_file("test_folder/missing.txt")
