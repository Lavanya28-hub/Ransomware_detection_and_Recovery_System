import re

def extract_features(raw_output, plugin_name):

    indicators = []
    pids = []
    encryption_time = "Not determined"

    if plugin_name == "windows.pslist":
        for line in raw_output.splitlines():
            if "encrypt" in line.lower():
                indicators.append("Possible encryption process detected")

                parts = line.split()
                if len(parts) > 2:
                    pids.append(parts[2])

    elif plugin_name == "windows.psscan":
        for line in raw_output.splitlines():
            if "hidden" in line.lower():
                indicators.append("Hidden process detected")

    elif plugin_name == "windows.handles":
        if ".enc" in raw_output.lower():
            indicators.append("Encrypted file handle found")

    elif plugin_name == "windows.info":
        if "kdbg" not in raw_output.lower():
            indicators.append("Possible memory corruption")

    return {
        "pids": pids,                 # ✅ ALWAYS RETURN
        "indicators": indicators,
        "encryption_time": encryption_time
    }