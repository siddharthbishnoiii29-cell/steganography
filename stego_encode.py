from PIL import Image
import struct
import os

SECRET_MESSAGE = "Cloud Counselage Internship Program"
CARRIER_IMAGE = "carrier.png.png"
OUTPUT_IMAGE = "encoded_output.png"


def encode_message(image_path, message, output_path):

    if not os.path.exists(image_path):
        print(f"Error: '{image_path}' not found.")
        print("Place carrier.png in the same folder as this script.")
        return

    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    message_bytes = message.encode("utf-8")
    payload = struct.pack(">I", len(message_bytes)) + message_bytes

    bits = "".join(format(byte, "08b") for byte in payload)

    if len(bits) > len(pixels) * 3:
        print("Error: Message is too large for this image.")
        return

    encoded_pixels = []
    bit_index = 0

    for r, g, b in pixels:

        if bit_index < len(bits):
            r = (r & 254) | int(bits[bit_index])
            bit_index += 1

        if bit_index < len(bits):
            g = (g & 254) | int(bits[bit_index])
            bit_index += 1

        if bit_index < len(bits):
            b = (b & 254) | int(bits[bit_index])
            bit_index += 1

        encoded_pixels.append((r, g, b))

    img.putdata(encoded_pixels)
    img.save(output_path)

    print("===================================")
    print("LSB Steganography Encoder")
    print("Intern ID : IP-11284")
    print("Name      : Siddharth Bishnoi")
    print("===================================")
    print("Carrier Image :", image_path)
    print("Output Image  :", output_path)
    print("Secret Message:", message)
    print("Status: Encoding Successful!")


if __name__ == "__main__":
    encode_message(CARRIER_IMAGE, SECRET_MESSAGE, OUTPUT_IMAGE)