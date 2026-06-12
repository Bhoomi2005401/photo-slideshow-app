import tkinter as tk
import time
from PIL import Image, ImageTk


root= tk.Tk()
root.title("Photo sideshow Album")

root.geometry("900x900")

image_paths= [
    r"C:\Users\Bhoomi\Pictures\Saved Pictures\pic\pic.jpg",
    r"C:\Users\Bhoomi\Pictures\Saved Pictures\pic\pic1.jpg",
    r"C:\Users\Bhoomi\Pictures\Saved Pictures\pic\pic3.jpg",
    r"C:\Users\Bhoomi\Pictures\Saved Pictures\pic\pic4.jpg",
    r"C:\Users\Bhoomi\Pictures\Saved Pictures\pic\pic5.jpg",
    
]
image_size= (700,700)
images=[]
for path in image_paths:
    img= Image.open(path)
    img= img.resize(image_size)
    images.append(img) 


final_images=[]
for img in images:
    photo=ImageTk.PhotoImage(img)
    final_images.append(photo)


image_label= tk.Label(root)
image_label.pack(pady=30)


def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image=photo
        root.update()
        time.sleep(2)

play_button= tk.Button(
    root,
    text="Play the Slideshow",
    font=("arial",17),
    command= start_slideshow
)

play_button.pack(pady=40)
root.mainloop()
