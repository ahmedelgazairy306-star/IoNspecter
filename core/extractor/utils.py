import os

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def list_all_files(path):
    files = []
    for root, _, filenames in os.walk(path):
        for f in filenames:
            files.append(os.path.join(root, f))
    return files
