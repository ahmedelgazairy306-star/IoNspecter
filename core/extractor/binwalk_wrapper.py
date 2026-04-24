import subprocess
import os
from core.config import Config

class BinwalkWrapper:
    def __init__(self, firmware_path, output_dir):
        self.firmware_path = firmware_path
        self.output_dir = output_dir

    def extract(self):
        os.makedirs(self.output_dir, exist_ok=True)

        cmd = [
            Config.BINWALK_PATH,
            "-e",
            self.firmware_path,
            "--directory",
            self.output_dir
        ]

        try:
            p = subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            p.wait(timeout=60)
            p.terminate()
        except Exception:
            try:
                p.kill()
            except:
                pass
