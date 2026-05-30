import tkinter as tk
from tkinter import colorchooser, filedialog

# Main window
root = tk.Tk()
root.title("Mini Paint")

# Canvas setup
canvas = tk.Canvas(root, bg="white", width=600, height=400)
canvas.pack()

# Brush settings
brush_color = "black"
brush_size = 5

# Draw function
def paint(event):
    x1, y1 = (event.x - brush_size), (event.y - brush_size)
    x2, y2 = (event.x + brush_size), (event.y + brush_size)
    canvas.create_oval(x1, y1, x2, y2, fill=brush_color, outline=brush_color)

canvas.bind("<B1-Motion>", paint)

# Change color
def change_color():
    global brush_color
    color = colorchooser.askcolor()[1]
    if color:
        brush_color = color

# Change brush size
def change_size(val):
    global brush_size
    brush_size = int(val)

# Clear canvas
def clear_canvas():
    canvas.delete("all")

# Save canvas
def save_canvas():
    file = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG files", "*.png")])
    if file:
        # Save canvas as postscript then convert
        canvas.postscript(file=file + ".ps", colormode='color')
        try:
            from PIL import Image
            img = Image.open(file + ".ps")
            img.save(file, "png")
        except ImportError:
            print("Install Pillow to enable saving as PNG")
# Toolbar
toolbar = tk.Frame(root)
toolbar.pack()

color_btn = tk.Button(toolbar, text="Color", command=change_color)
color_btn.pack(side=tk.LEFT)

size_slider = tk.Scale(toolbar, from_=1, to=20, orient=tk.HORIZONTAL, command=change_size)
size_slider.set(5)
size_slider.pack(side=tk.LEFT)

clear_btn = tk.Button(toolbar, text="Clear", command=clear_canvas)
clear_btn.pack(side=tk.LEFT)

save_btn = tk.Button(toolbar, text="Save", command=save_canvas)
save_btn.pack(side=tk.LEFT)

root.mainloop()