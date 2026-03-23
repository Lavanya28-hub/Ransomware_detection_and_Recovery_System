import re

def infer_encrypted_folder(vol_output: str) -> str:
    """
    Infer encrypted folder path from Volatility output
    using file handles and encrypted extensions.
    """

    possible_paths = []
    folder_score = {}

    for line in vol_output.splitlines():
        l = line.lower()

        # Look for encrypted file extensions
        if ".enc" in l or ".locked" in l:
            path_match = re.search(r"[a-zA-Z]:\\[^ ]+", line)
            if path_match:
                full_path = path_match.group()

                # Extract parent folder
                folder = "\\".join(full_path.split("\\")[:-1])
                possible_paths.append(folder)

    # Score folders (most frequent = most likely encrypted)
    for folder in possible_paths:
        folder_score[folder] = folder_score.get(folder, 0) + 1

    if folder_score:
        inferred = max(folder_score, key=folder_score.get)
        return inferred

    return "Encrypted folder path not directly recoverable from memory"
