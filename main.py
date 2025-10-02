from PIL import Image
import imagehash
import tkinter as tk
from tkinter import filedialog, messagebox, Tk 

# Initialize Tkinter root (window)
root = tk.Tk()
root.withdraw()  # Hide the root window

# Ask to user for image file path
image_path1 = filedialog.askopenfilename(title="Select the first image file", initialdir="C:\\")
if not image_path1:
    messagebox.showerror("Error", "No file selected for the first image.")
    exit()

image_path2 = filedialog.askopenfilename(title="Select the second image file", initialdir="C:\\")
if not image_path2:
    messagebox.showerror("Error", "No file selected for the second image.")
    exit()

# Load the images
image1 = Image.open(image_path1)
image2 = Image.open(image_path2)

# Calculate the minimum size
min_size = (min(image1.size[0], image2.size[0]), min(image1.size[1], image2.size[1]))

# Resize images to the same size
image1 = image1.resize(min_size).convert("RGB")
image2 = image2.resize(min_size).convert("RGB")

# Compute the hashes
hash_size = 64
hash1 = imagehash.phash(image1, hash_size = hash_size)
hash2 = imagehash.phash(image2, hash_size = hash_size)

# Compare the hashes
distance = hash1 - hash2
total_bits = hash_size * hash_size
similarity_percent = (1 - distance / total_bits) * 100 

# Display the similarity percentage in a message box
messagebox.showinfo("Image Similarity", f"Similarity: {similarity_percent:.2f}%")

# Display the hashes
print(f"Hash of image 1: {hash1}")
print(f"Hash of image 2: {hash2}")

# Keep the Tkinter window running
root.mainloop()
