import hashlib
import json
from pathlib import Path

# Folder containing files to check
target_folder = Path("sample_files")
target_folder.mkdir(exist_ok=True)

# Create sample files for testing
(target_folder / "file1.txt").write_text(
    "Cybersecurity Integrity Lab", encoding="utf-8"
)
(target_folder / "file2.txt").write_text(
    "Python SHA-256 Manifest", encoding="utf-8"
)

manifest = {}

for file_path in sorted(target_folder.iterdir()):
    if file_path.is_file():
        file_hash = hashlib.sha256(file_path.read_bytes()).hexdigest()
        manifest[file_path.name] = file_hash

# Save hashes in a JSON manifest
manifest_path = Path("integrity_manifest.json")
manifest_path.write_text(
    json.dumps(manifest, indent=4), encoding="utf-8"
)

print("Integrity Manifest Lab")
print("----------------------")
for filename, file_hash in manifest.items():
    print(f"{filename}: {file_hash}")

print("\nManifest saved:", manifest_path)
print("Total files checked:", len(manifest))

# Test file modification
(target_folder / "file1.txt").write_text(
    "This file has been modified!", encoding="utf-8"
)

print("\nAfter Modification Test")
print("-----------------------")

for filename, original_hash in manifest.items():
    file_path = target_folder / filename
    current_hash = hashlib.sha256(file_path.read_bytes()).hexdigest()

    if current_hash == original_hash:
        print(f"{filename}: INTEGRITY OK")
    else:
        print(f"{filename}: FILE MODIFIED")
print("\nIntegrity Verification")
print("----------------------")

for filename, original_hash in manifest.items():
    file_path = target_folder / filename

    current_hash = hashlib.sha256(file_path.read_bytes()).hexdigest()

    if current_hash == original_hash:
        print(f"{filename}: INTEGRITY OK")
    else:
        print(f"{filename}: FILE MODIFIED")