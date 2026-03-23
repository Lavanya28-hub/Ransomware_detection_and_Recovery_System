import subprocess

VOL_PATH = "D:/My_Projects/framework_ransomeware/volatility3/vol.py"

def run_volatility(dump_path, plugin):
    cmd = [
        "python", VOL_PATH,
        "-f", dump_path,
        plugin
    ]

    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        errors="ignore"
    )

    return result.stdout
