#!/usr/bin/env python3
"""Hex dump viewer like xxd."""
import sys

def hexdump(data, width=16, offset=0):
    lines = []
    for i in range(0, len(data), width):
        chunk = data[i:i+width]
        hex_part = ' '.join(f'{b:02x}' for b in chunk)
        ascii_part = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
        lines.append(f"{offset+i:08x}  {hex_part:<{width*3-1}}  |{ascii_part}|")
    return '\n'.join(lines)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        data = sys.stdin.buffer.read()
    else:
        with open(sys.argv[1], 'rb') as f:
            n = int(sys.argv[2]) if len(sys.argv) > 2 else None
            data = f.read(n)
    print(hexdump(data))
    print(f"\n{len(data)} bytes")
