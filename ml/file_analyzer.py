import os
import math
from collections import Counter

from ml.advanced_analyzer import detect_dlls, detect_mutex


# Calculate entropy
def calculate_entropy(file_path):

    with open(file_path, "rb") as f:
        data = f.read()

    if not data:
        return 0

    counter = Counter(data)
    length = len(data)

    entropy = 0

    for count in counter.values():
        p = count / length
        entropy -= p * math.log2(p)

    return entropy


# Analyze file
def analyze_file(file_path):

    # File size
    size_kb = os.path.getsize(file_path) // 1024

    # File extension (WITHOUT DOT)
    ext = os.path.splitext(file_path)[1].lower().replace(".", "")

    # File type
    if ext in ["exe", "bat"]:
        file_type = "Executable"
    elif ext in ["txt", "pdf", "doc"]:
        file_type = "Document"
    elif ext in ["zip", "rar"]:
        file_type = "Archive"
    else:
        file_type = "Script"


    # Entropy
    entropy = calculate_entropy(file_path)


    # Simulated behavior
    if entropy > 7.2:

        registry = 50
        process = 120
        network = "High"
        encryption = "Full"

    else:

        registry = 5
        process = 15
        network = "Low"
        encryption = "None"


    # Advanced analysis
    dlls = detect_dlls(file_path)
    mutexes = detect_mutex(file_path)


    return {
        "File_Size_KB": size_kb,
        "File_Type": file_type,
        "Extension": ext,          # ✅ IMPORTANT
        "Registry_Changes": registry,
        "Process_Actions": process,
        "Network_Activity": network,
        "Encryption_Activity": encryption,
        "DLLs_Detected": dlls,
        "Mutex_Detected": mutexes,
        "Entropy": round(entropy, 2)   # ✅ ALSO SEND ENTROPY
    }
