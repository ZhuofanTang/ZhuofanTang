#!/usr/bin/env python3
"""
Simple script to create placeholder PNG icons for the extension.
Requires Python 3 with no external dependencies.
Creates minimal valid PNG files with solid colors.
"""

import struct
import zlib

def create_png(width, height, color_rgb):
    """
    Create a simple PNG file with a solid color.
    color_rgb: tuple of (r, g, b) values 0-255
    """
    # PNG signature
    png_signature = b'\x89PNG\r\n\x1a\n'

    # IHDR chunk (image header)
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_chunk = create_chunk(b'IHDR', ihdr_data)

    # IDAT chunk (image data)
    # Create raw image data (RGB, one row at a time)
    raw_data = b''
    row_data = bytes([color_rgb[0], color_rgb[1], color_rgb[2]]) * width
    for _ in range(height):
        raw_data += b'\x00' + row_data  # \x00 is the filter type (none)

    compressed_data = zlib.compress(raw_data, 9)
    idat_chunk = create_chunk(b'IDAT', compressed_data)

    # IEND chunk (end of file)
    iend_chunk = create_chunk(b'IEND', b'')

    return png_signature + ihdr_chunk + idat_chunk + iend_chunk

def create_chunk(chunk_type, data):
    """Create a PNG chunk with type, data, and CRC."""
    length = struct.pack('>I', len(data))
    crc = zlib.crc32(chunk_type + data) & 0xffffffff
    crc_bytes = struct.pack('>I', crc)
    return length + chunk_type + data + crc_bytes

def main():
    # Create icons with a nice purple/blue color
    color = (102, 126, 234)  # #667eea in RGB

    sizes = [16, 48, 128]

    for size in sizes:
        png_data = create_png(size, size, color)
        filename = f'icon{size}.png'
        with open(filename, 'wb') as f:
            f.write(png_data)
        print(f'Created {filename} ({size}x{size})')

if __name__ == '__main__':
    main()
