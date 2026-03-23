import re


# Detect DLL references
def detect_dlls(file_path):

    dlls = []

    try:
        with open(file_path, "rb") as f:
            data = f.read()

        strings = re.findall(b"[A-Za-z0-9_\\.]{5,}", data)

        for s in strings:

            text = s.decode(errors="ignore")

            if text.lower().endswith(".dll"):
                dlls.append(text)

    except:
        pass

    return list(set(dlls))


# Detect Mutex patterns
def detect_mutex(file_path):

    mutexes = []

    try:
        with open(file_path, "rb") as f:
            data = f.read()

        strings = re.findall(b"[A-Za-z0-9_\\\\]{6,}", data)

        for s in strings:

            text = s.decode(errors="ignore")

            if "mutex" in text.lower() or "global\\" in text.lower():
                mutexes.append(text)

    except:
        pass

    return list(set(mutexes))
