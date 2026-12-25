#!/usr/bin/env python3
"""Usage: apply_bps.py ORIGINAL.nds PATCH.bps OUTPUT.nds   (Python 3, nothing else needed)"""
import sys
import zlib


def apply(source, patch):
    if patch[:4] != b'BPS1' or zlib.crc32(patch[:-4]) != int.from_bytes(patch[-4:], 'little'):
        raise SystemExit('The patch file is damaged. Download it again.')
    if zlib.crc32(source) != int.from_bytes(patch[-12:-8], 'little'):
        raise SystemExit('This is not the right original ROM (or it has already been patched).')
    pos = 4

    def number():
        nonlocal pos
        value, shift = 0, 1
        while True:
            byte = patch[pos]; pos += 1
            value += (byte & 0x7f) * shift
            if byte & 0x80:
                return value
            shift <<= 7
            value += shift
    number()
    size = number()
    skip = number()
    pos += skip
    out = bytearray()
    source_at = target_at = 0
    while pos < len(patch) - 12:
        action = number()
        length = (action >> 2) + 1
        if action & 3 == 0:
            out += source[len(out):len(out) + length]
        elif action & 3 == 1:
            out += patch[pos:pos + length]; pos += length
        else:
            step = number()
            step = -(step >> 1) if step & 1 else step >> 1
            if action & 3 == 2:
                source_at += step
                out += source[source_at:source_at + length]; source_at += length
            else:
                target_at += step
                if target_at + length <= len(out):
                    out += out[target_at:target_at + length]
                else:
                    unit = bytes(out[target_at:])
                    out += (unit * (length // len(unit) + 1))[:length]
                target_at += length
    if len(out) != size or zlib.crc32(out) != int.from_bytes(patch[-8:-4], 'little'):
        raise SystemExit('Patching failed: the result does not match.')
    return out


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit(__doc__)
    with open(sys.argv[1], 'rb') as f: rom = f.read()
    with open(sys.argv[2], 'rb') as f: bps = f.read()
    result = apply(rom, bps)
    with open(sys.argv[3], 'wb') as f: f.write(result)
    print('Done:', sys.argv[3])
