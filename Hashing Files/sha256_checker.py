
import hashlib
import os
import tempfile


# ==========================================
# CONFIGURATION
# ==========================================

TEST_FOLDER = "test_folder"
CHUNK_SIZE = 4096


# ==========================================
# FUNCTION 1: HASH ANY FILE
# ==========================================

def hash_file(path):

    sha256_hash = hashlib.sha256()

    with open(path, "rb") as file:

        for chunk in iter(lambda: file.read(CHUNK_SIZE), b""):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


# ==========================================
# FUNCTION 2: CREATE TEST FILES
# ==========================================

def setup_test_folder():

    os.makedirs(TEST_FOLDER, exist_ok=True)

    sample_files = {
        "file1.txt": "Hello SkillMe",
        "file2.txt": "Learning Python",
        "file3.txt": "Cybersecurity Project",
        "file4.txt": "SHA256 Testing",
        "file5.txt": "File Integrity",
        "file6.txt": "My First Internship"
    }

    for filename, content in sample_files.items():

        path = os.path.join(TEST_FOLDER, filename)

        if not os.path.exists(path):
            try:
                with open(path, "x", encoding="utf-8") as file:
                    file.write(content)

            except FileExistsError:
                pass

    print("Test folder is ready.")


# ==========================================
# FUNCTION 3: HASH EVERY FILE IN TEST FOLDER
# ==========================================

def scan_test_folder():

    if not os.path.isdir(TEST_FOLDER):
        print("Error: Test folder not found!")
        return

    print("\n========== TEST FOLDER SCAN ==========")

    files = sorted(os.listdir(TEST_FOLDER))

    if not files:
        print("Test folder is empty.")
        return

    successful = 0
    failed = 0

    for filename in files:

        path = os.path.join(TEST_FOLDER, filename)

        if not os.path.isfile(path):
            continue

        try:
            file_hash = hash_file(path)

            print("\nFile:", filename)
            print("SHA-256:", file_hash)

            successful += 1

        except (OSError, PermissionError) as error:

            print("\nCould not read:", filename)
            print("Reason:", error)

            failed += 1

    print("\n========== SCAN SUMMARY ==========")
    print("Successfully hashed:", successful)
    print("Failed:", failed)


# ==========================================
# FUNCTION 4: HASH A SINGLE FILE
# ==========================================

def calculate_file_hash():

    path = input("\nEnter file path: ").strip().strip('"')

    if not os.path.isfile(path):
        print("Error: File does not exist!")
        return

    try:
        result = hash_file(path)

        print("\nFile:", path)
        print("SHA-256:", result)
        print("Hash Length:", len(result))

    except OSError as error:
        print("Error reading file:", error)


# ==========================================
# FUNCTION 5: COMPARE TWO FILES
# ==========================================

def compare_files():

    file1 = input("\nEnter first file path: ").strip().strip('"')
    file2 = input("Enter second file path: ").strip().strip('"')

    if not os.path.isfile(file1):
        print("Error: First file not found!")
        return

    if not os.path.isfile(file2):
        print("Error: Second file not found!")
        return

    try:

        hash1 = hash_file(file1)
        hash2 = hash_file(file2)

        print("\n========== FILE COMPARISON ==========")
        print("First Hash:", hash1)
        print("Second Hash:", hash2)

        if hash1 == hash2:
            print("\nRESULT: File contents are identical.")
        else:
            print("\nRESULT: File contents are different!")

    except OSError as error:
        print("Error reading files:", error)


# ==========================================
# FUNCTION 6: AVALANCHE EFFECT
# ==========================================

def demonstrate_avalanche():

    original = "Hello World"
    modified = "Hello world"

    try:

        with tempfile.TemporaryDirectory() as temp_dir:

            file1 = os.path.join(temp_dir, "original.txt")
            file2 = os.path.join(temp_dir, "modified.txt")

            with open(file1, "w", encoding="utf-8") as file:
                file.write(original)

            with open(file2, "w", encoding="utf-8") as file:
                file.write(modified)

            hash1 = hash_file(file1)
            hash2 = hash_file(file2)

            print("\n========== AVALANCHE EFFECT ==========")

            print("Original:", original)
            print("Original Hash:", hash1)

            print("\nModified:", modified)
            print("Modified Hash:", hash2)

            if hash1 != hash2:
                print("\nRESULT: Hashes are different!")
                print("A tiny change produces a different hash.")

    except OSError as error:
        print("Demonstration error:", error)


# ==========================================
# FUNCTION 7: AUTOMATED INTEGRITY TEST
# ==========================================

def integrity_test():

    print("\n========== INTEGRITY TEST ==========")

    if not os.path.isdir(TEST_FOLDER):
        print("Error: Test folder not found!")
        return

    files = sorted(os.listdir(TEST_FOLDER))
    files = [
        f for f in files
        if os.path.isfile(os.path.join(TEST_FOLDER, f))
    ]

    if not files:
        print("No files available for testing.")
        return

    first_results = {}
    second_results = {}

    try:

        for filename in files:
            path = os.path.join(TEST_FOLDER, filename)
            first_results[filename] = hash_file(path)

        for filename in files:
            path = os.path.join(TEST_FOLDER, filename)
            second_results[filename] = hash_file(path)

    except OSError as error:
        print("Could not complete test:", error)
        return

    if first_results == second_results:
        print("PASS: Unchanged files produce identical hashes.")
    else:
        print("FAIL: Hash results changed between scans.")


# ==========================================
# FUNCTION 8: MAIN MENU
# ==========================================

def main():

    print("\nSHA-256 FILE INTEGRITY CHECKER")
    print("Educational file integrity monitoring tool")

    setup_test_folder()

    while True:

        print("\n===================================")
        print("             MAIN MENU")
        print("===================================")

        print("1. Calculate SHA-256 of a File")
        print("2. Scan All Files in Test Folder")
        print("3. Compare Two Files")
        print("4. Demonstrate Avalanche Effect")
        print("5. Test Hash Repeatability")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            calculate_file_hash()

        elif choice == "2":
            scan_test_folder()

        elif choice == "3":
            compare_files()

        elif choice == "4":
            demonstrate_avalanche()

        elif choice == "5":
            integrity_test()

        elif choice == "6":
            print("\nThank you for using SHA-256 Checker!")
            break

        else:
            print("Invalid choice! Select 1-6.")


# ==========================================
# START PROGRAM
# ==========================================

if __name__ == "__main__":
    main()