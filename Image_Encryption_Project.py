from PIL import Image
import numpy as np

# Encryption Function
def encrypt_image(image_path, key):
    img = Image.open(image_path)
    img_array = np.array(img, dtype=np.int32)

    encrypted_array = (img_array + key) % 256

    encrypted_img = Image.fromarray(encrypted_array.astype(np.uint8))
    encrypted_img.save("encrypted_image.png")

    print("Image Encrypted Successfully!")
    print("Saved as encrypted_image.png")


# Decryption Function
def decrypt_image(image_path, key):
    img = Image.open(image_path)
    img_array = np.array(img, dtype=np.int32)

    decrypted_array = (img_array - key) % 256

    decrypted_img = Image.fromarray(decrypted_array.astype(np.uint8))
    decrypted_img.save("decrypted_image.png")

    print("Image Decrypted Successfully!")
    print("Saved as decrypted_image.png")


# Main Program
choice = input("Enter E for Encryption or D for Decryption: ").upper()
key = int(input("Enter Secret Key (0-255): "))
path = input("Enter Image Path: ")

if choice == "E":
    encrypt_image(path, key)

elif choice == "D":
    decrypt_image(path, key)

else:
    print("Invalid Choice!")
