import subprocess

def clamav_scan(path):
    try:
        result = subprocess.run(
            ["clamscan", path],
            capture_output=True,
            text=True
        )

        if "FOUND" in result.stdout:
            return True
        return False
    except:
        return False
