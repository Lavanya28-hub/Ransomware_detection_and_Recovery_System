import os

OUTPUT_DIR = "output"

def save_features(analysis, dump_path, plugin):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_file = os.path.join(OUTPUT_DIR, "ransomware_features.txt")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"Memory Dump: {dump_path}\n")
        f.write(f"Volatility Plugin: {plugin}\n\n")

        f.write("=== Suspicious Indicators ===\n")
        for ind in analysis["indicators"]:
            f.write(ind + "\n")

        f.write("\n=== Encryption Time Estimate ===\n")
        f.write(analysis["encryption_time"] + "\n")

        f.write("\n=== Suspected Ransomware PIDs ===\n")
        for pid in analysis["pids"]:
            f.write(pid + "\n")
