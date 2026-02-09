import yara
import os

# IMPORTANT: absolute path to rules file
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES_PATH = os.path.join(BASE_DIR, "security", "rules.yar")

rules = yara.compile(filepath=RULES_PATH)

def yara_scan_file(path):
    """
    Safely scan files or directories using YARA.
    Returns number of rule matches.
    """

    total_matches = 0

    # Case 1: single file
    if os.path.isfile(path):
        try:
            matches = rules.match(path)
            return len(matches)
        except:
            return 0

    # Case 2: directory (recursive scan)
    if os.path.isdir(path):
        for root, _, files in os.walk(path):
            for file in files:
                file_path = os.path.join(root, file)
                try:
                    matches = rules.match(file_path)
                    total_matches += len(matches)
                except:
                    pass

    return total_matches
