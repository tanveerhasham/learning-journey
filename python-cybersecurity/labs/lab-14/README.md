# Lab 14 — Integrity Manifest

## Objective
Create a SHA-256 integrity manifest for test files, save the hashes in JSON format, and detect whether a file has changed by comparing its current hash with the recorded hash.

## Tools
- Python 3.14.2
- PyCharm and the project virtual environment
- Python standard-library modules: `hashlib`, `json`, and `pathlib`

## Method
1. Created two test files in a dedicated `sample_files` folder.
2. Calculated each file's SHA-256 digest.
3. Saved the original filename-to-hash mapping in `integrity_manifest.json`.
4. Verified the unchanged files against the recorded hashes.
5. Changed the contents of `file1.txt` and recalculated both hashes.
6. Compared the new hashes with the original manifest to identify the modified file.

## Observed Results
The initial manifest contained two files:

- `file1.txt`: `ff33cc9b79cd93969059e0e464d60d1f4e9de28b846f4ace0e23d8bab0c85fce`
- `file2.txt`: `8a28226063baba8e9fe3d762c38a3040379e43ad62ee52876979bff2bd09bb48`

The first verification passed for both unchanged files. After modifying `file1.txt`, the program reported:

- `file1.txt: FILE MODIFIED`
- `file2.txt: INTEGRITY OK`

The program completed successfully with exit code 0.

## Evidence
![Lab 14 — Integrity Manifest test output](../screenshort/lab-14/Screenshot%202026-12-14%20110451.png)

- [Python source code](../screenshort/lab-14/lab14_integrity_manifest.py)
- [Generated JSON manifest](../screenshort/lab-14/integrity_manifest.json)
- [Sample file 1](../screenshort/lab-14/sample_files/file1.txt)
- [Sample file 2](../screenshort/lab-14/sample_files/file2.txt)

## Security Learning
SHA-256 produces a fixed-length digest based on file contents. A changed file normally produces a different digest, which makes hash comparison useful for detecting unexpected file changes. A hash manifest is only trustworthy if the reference manifest itself is protected; an attacker who can alter both a file and its manifest may conceal tampering.

## Lab Status
Completed — SHA-256 manifest generation, JSON storage, unchanged-file verification, and modified-file detection were demonstrated with test files.
