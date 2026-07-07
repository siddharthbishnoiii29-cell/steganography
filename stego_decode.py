from PIL import Image
import struct
import os

ENCODED_IMAGE = "encoded_output.png"


def decode_message(image_path):

    if not os.path.exists(image_path):
        print(f"Error: '{image_path}' not found.")
        return

    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    bits = ""

    # Extract LSBs
    for r, g, b in pixels:
        bits += str(r & 1)
        bits += str(g & 1)
        bits += str(b & 1)

    # Convert bits into bytes
    data = bytearray()

    for i in range(0, len(bits), 8):
        byte = bits[i:i + 8]
        if len(byte) < 8:
            break
        data.append(int(byte, 2))

    # Read first 4 bytes (message length)
    message_length = struct.unpack(">I", data[:4])[0]

    # Read the message
    message_bytes = data[4:4 + message_length]

    message = message_bytes.decode("utf-8")

    print("=" * 40)
    print("LSB Steganography Decoder")
    print("Intern ID : IP-11284")
    print("Name      : Siddharth Bishnoi")
    print("=" * 40)
    print("Encoded Image :", image_path)
    print("Recovered Message: ")
    print(message)
    print("=" * 40)


if __name__ == "__main__":
    decode_message(ENCODED_IMAGE)