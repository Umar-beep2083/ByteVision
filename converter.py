from PIL import Image
import numpy as np
import os
import argparse

def binary_to_grayscale(filepath, width=256):
    """
    Converts a raw executable binary (.exe, .dll, .elf) into a 2D grayscale image.
    This allows CNNs to identify structural patterns of malware without execution.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Target binary {filepath} not found.")
        
    with open(filepath, 'rb') as f:
        content = f.read()
    
    hex_data = np.frombuffer(content, dtype=np.uint8)
    length = len(hex_data)
    
    height = length // width
    if length % width != 0:
        height += 1
        pad_len = (height * width) - length
        hex_data = np.pad(hex_data, (0, pad_len), mode='constant')
        
    img_array = np.reshape(hex_data, (height, width))
    img = Image.fromarray(img_array, mode='L')
    return img

if __name__ == '__main__':
    print("[*] ByteVision Converter Initialized.")
    print("[*] Waiting for binary ingest paths... 🚧")
