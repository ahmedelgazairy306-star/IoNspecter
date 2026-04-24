import os

from core.config import Config
from core.exceptions import ExtractionError
from core.extractor.utils import ensure_dir, list_all_files
from core.extractor.binwalk_wrapper import BinwalkWrapper
from core.extractor.filesystem import FilesystemAnalyzer


class FirmwareExtractor:
    def __init__(self, firmware_path: str):
        self.firmware_path = firmware_path
        self.output_dir = Config.EXTRACTION_DIR

    def extract(self):
        print("STARTED EXTRACTION")

        self._validate()
        self._prepare()

        self._extract_firmware()

        fs_data = self._analyze_filesystem()

        print("FILESYSTEM ANALYZED")

        result = self._build_result(fs_data)

        print("FINISHED EXTRACTION")

        return result

    def _validate(self):
        if not os.path.isfile(self.firmware_path):
            raise ExtractionError("Invalid firmware file")

    def _prepare(self):
        ensure_dir(self.output_dir)

    def _extract_firmware(self):
        bw = BinwalkWrapper(self.firmware_path, self.output_dir)
        bw.extract()

    def _analyze_filesystem(self):
        analyzer = FilesystemAnalyzer(self.output_dir)
        return analyzer.analyze()

    def _build_result(self, fs_data):
        return {
            "type": "firmware_analysis",
            "value": {
                "output_dir": self.output_dir,
                "rootfs": fs_data.get("rootfs"),
                "binaries": fs_data.get("binaries"),
                "configs": fs_data.get("configs"),
                "files": list_all_files(self.output_dir)
            },
            "source": self.firmware_path,
            "confidence": "high"
        }
