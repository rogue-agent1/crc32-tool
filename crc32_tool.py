#!/usr/bin/env python3
"""CRC32 checksum calculator."""
import sys
def crc32(data):
    if isinstance(data, str): data = data.encode()
    crc = 0xFFFFFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1: crc = (crc >> 1) ^ 0xEDB88320
            else: crc >>= 1
    return crc ^ 0xFFFFFFFF
if __name__ == "__main__":
    inputs = sys.argv[1:] or ["Hello, World!", "test", "CRC32 checksum", ""]
    for s in inputs: print(f"  crc32({s!r}) = 0x{crc32(s):08X}")
