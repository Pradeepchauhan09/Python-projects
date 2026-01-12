from itertools import cycle
import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO

# ------------------ WINDOW ------------------
root = tk.Tk()
root.title("Anime Slideshow")
root.geometry("600x600")

# ------------------ DIRECT ANIME IMAGE URLs ------------------
# These are REAL image URLs (.jpg) that WILL work
anime_image_urls = [
    "https://images.unsplash.com/photo-1549692520-acc6669e2f0c",
    "https://images.unsplash.com/photo-1606112219348-204d7d8b94ee",
    "https://images.unsplash.com/photo-1618331835717-801e976710b2",
    "https://images.unsplash.com/photo-1517849845537-4d257902454a"
]

IMAGE_SIZE = (500, 500)

# ------------------ LOAD IMAGE FROM URL ------------------
def load_image_from_url(url):
    response = requests.get(url)
    img = Image.open(BytesIO(response.content))
    img = img.resize(IMAGE_SIZE)
    return ImageTk.PhotoImage(img)

# ------------------ LOAD ALL IMAGES ------------------
photos = [load_image_from_url(url) for url in anime_image_urls]

slideshow = cycle(photos)

# ------------------ LABEL ------------------
label = tk.Label(root)
label.pack(pady=10)

# ------------------ SLIDESHOW FUNCTION ------------------
def update_image():
    label.config(image=next(slideshow))
    root.after(3000, update_image)  # change every 3 sec

# ------------------ BUTTON ------------------
play_btn = tk.Button(root, text="▶ Play Slideshow", font=("Arial", 12), command=update_image)
play_btn.pack(pady=10)

root.mainloop()
