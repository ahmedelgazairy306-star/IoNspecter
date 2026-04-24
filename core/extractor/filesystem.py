import os

class FilesystemAnalyzer:
    def __init__(self, path):
        self.path = path

    def analyze(self):
        rootfs = None
        binaries = []
        configs = []

        for root, dirs, files in os.walk(self.path):

            if "etc" in dirs and "bin" in dirs:
                rootfs = root

            if any(d in ["bin", "sbin", "usr/bin"] for d in dirs):
                binaries.append(root)

            for f in files:
                full = os.path.join(root, f)

                if f.endswith(".conf") or "passwd" in f or "shadow" in f:
                    configs.append(full)

        return {
            "rootfs": rootfs,
            "binaries": binaries,
            "configs": configs
        }
