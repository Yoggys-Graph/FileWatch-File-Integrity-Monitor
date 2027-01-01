import hashlib
import json
import os
import sys

FOLDER = "test_folder"
BASELINE_FILE = "baseline.json"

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

def build_snapshot(folder):
    snapshot = {}
    for root, dirs, files in os.walk(folder):
        dirs.sort()
        for name in sorted(files):
            path = os.path.join(root, name)
            relative_path = os.path.relpath(path, folder).replace(os.sep, "/")
            file_hash = hash_file(path)
            if file_hash is not None:
                snapshot[relative_path] = file_hash
    return snapshot

def save_baseline(folder, baseline_file=BASELINE_FILE):
    snapshot = build_snapshot(folder)
    with open(baseline_file, "w") as file:
        json.dump(snapshot, file, indent=2, sort_keys=True)
    return snapshot

def load_baseline(baseline_file=BASELINE_FILE):
    try:
        with open(baseline_file, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"ERROR: Baseline not found: {baseline_file}")
        print("Run the baseline command first.")
        return None

def compare_snapshots(old, new):
    old_paths = set(old)
    new_paths = set(new)

    added = sorted(new_paths - old_paths)
    deleted = sorted(old_paths - new_paths)
    modified = sorted(
        path for path in old_paths & new_paths
        if old[path] != new[path]
    )

    return {
        "added": added,
        "modified": modified,
        "deleted": deleted,
    }

def print_changes(changes):
    if not any(changes.values()):
        print("No changes detected.")
        return
    for label in ("added", "modified", "deleted"):
        print(f"\n{label.upper()} ({len(changes[label])}):")
        for path in changes[label]:
            print(f"  {path}")

def run_check(folder, baseline_file=BASELINE_FILE):
    baseline = load_baseline(baseline_file)
    if baseline is None:
        return None
    current = build_snapshot(folder)
    changes = compare_snapshots(baseline, current)
    print_changes(changes)
    return changes

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("baseline", "check"):
        print("Usage: python filewatch.py baseline")
        print("       python filewatch.py check")
        return
    command = sys.argv[1]
    if command == "baseline":
        snapshot = save_baseline(FOLDER)
        print(f"Baseline saved: {len(snapshot)} files -> {BASELINE_FILE}")
    else:
        run_check(FOLDER)

if __name__ == "__main__":
    main()
