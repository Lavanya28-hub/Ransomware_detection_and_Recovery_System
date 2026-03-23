from datetime import datetime

def extract_suspicious_pids(pslist_output):
    """
    Extract PIDs of python.exe / powershell.exe
    along with their start time
    """
    suspicious = []

    for line in pslist_output.splitlines():
        if "python.exe" in line.lower() or "powershell.exe" in line.lower():
            parts = line.split()
            try:
                pid = int(parts[2])
                start_time = " ".join(parts[-5:-1])
                suspicious.append({
                    "pid": pid,
                    "start_time": start_time,
                    "raw": line
                })
            except:
                continue

    return suspicious
