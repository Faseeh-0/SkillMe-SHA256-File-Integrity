
# SHA-256 File Integrity Checker

## Project Overview

Developed as part of my SkillMe Cybersecurity Internship.

This Python project calculates SHA-256 hashes of files and monitors file integrity by detecting changes in file contents.

## Features

- SHA-256 file hash calculation.
- Automatic hashing of every file in test_folder.
- File comparison using SHA-256.
- Avalanche Effect demonstration.
- Hash repeatability testing.
- Error handling for missing and unreadable files.
- Chunk-based file reading (4096 bytes).

## Technologies

- Python 3.12.10
- Visual Studio Code
- hashlib
- os
- tempfile

## How to Run

1. Install Python 3.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python sha256_checker.py
```

## Testing

The project uses six sample text files in test_folder.

Tests include:

- Hashing every file.
- Changing one character and checking the hash.
- Repeated hashing of unchanged files.
- Missing file handling.
- Independent hash verification.

## Legal and Ethical Notice

Scanning or attacking computer systems, networks, or files that you do not own or have explicit written permission to test is illegal and unethical.

This tool only monitors files inside its designated test_folder and files explicitly selected by the user.

Use this tool only on files you own or are authorized to test.

## SHA-256 vs SHA-1

SHA-256 is preferred because it provides stronger collision resistance.

SHA-1 is considered cryptographically weak and is not recommended for security-sensitive integrity verification.

## Conclusion

This project demonstrates practical file integrity checking using SHA-256 hashing and introduces important cybersecurity concepts.
