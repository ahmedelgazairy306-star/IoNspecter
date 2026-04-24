from core.extractor.extractor import FirmwareExtractor

firmware = "/home/kali/IoNspecter/openwrt-23.05.3-x86-64-generic-squashfs-combined.img"

extractor = FirmwareExtractor(firmware)
result = extractor.extract()

print(result)
