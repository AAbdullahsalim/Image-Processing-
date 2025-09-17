import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class ImageProcessorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Image Processor")
        self.root.geometry("1100x600")

        self.original_image = None
        self.tk_original = None
        self.tk_processed = None

        controls_frame = tk.Frame(root, width=300)
        controls_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)
        controls_frame.pack_propagate(False)

        display_frame = tk.Frame(root)
        display_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Button(controls_frame, text="Load Image", command=self.load_image).pack(fill=tk.X, pady=5)

        tk.Label(controls_frame, text="1. Color Channel Separation", font=("Helvetica", 12, "bold")).pack(pady=(10, 2))
        tk.Button(controls_frame, text="Show Red Channel", command=lambda: self.show_channel('R')).pack(fill=tk.X, pady=2)
        tk.Button(controls_frame, text="Show Green Channel", command=lambda: self.show_channel('G')).pack(fill=tk.X, pady=2)
        tk.Button(controls_frame, text="Show Blue Channel", command=lambda: self.show_channel('B')).pack(fill=tk.X, pady=2)

        tk.Label(controls_frame, text="2. Spatial Reduction", font=("Helvetica", 12, "bold")).pack(pady=(20, 2))
        tk.Label(controls_frame, text="New Width:").pack(anchor='w')
        self.entry_width = tk.Entry(controls_frame)
        self.entry_width.pack(fill=tk.X)
        tk.Label(controls_frame, text="New Height:").pack(anchor='w')
        self.entry_height = tk.Entry(controls_frame)
        self.entry_height.pack(fill=tk.X)
        tk.Button(controls_frame, text="Reduce Image", command=self.reduce_image_on_canvas).pack(fill=tk.X, pady=10)

        self.lbl_original_image = tk.Label(display_frame, text="Original Image Appears Here")
        self.lbl_original_image.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        self.lbl_processed_image = tk.Label(display_frame, text="Processed Image Appears Here")
        self.lbl_processed_image.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5)

    def load_image(self):
        file_path = filedialog.askopenfilename()
        if not file_path: return

        try:
            self.original_image = Image.open(file_path).convert("RGB")
            
            display_copy = self.original_image.copy()
            display_copy.thumbnail((400, 400))
            self.tk_original = ImageTk.PhotoImage(display_copy)
            
            self.lbl_original_image.config(image=self.tk_original, text="")
            self.lbl_processed_image.config(image="", text="Output will be shown here")

        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {e}")

    def show_channel(self, channel_char):
        if not self.original_image:
            messagebox.showwarning("Warning", "Please load an image first.")
            return

        width, height = self.original_image.size
        channel_image = Image.new('RGB', (width, height))
        
        original_pixels = self.original_image.load()
        channel_pixels = channel_image.load()

        for y in range(height):
            for x in range(width):
                r, g, b = original_pixels[x, y]
                
                if channel_char == 'R':
                    channel_pixels[x, y] = (r, 0, 0)
                elif channel_char == 'G':
                    channel_pixels[x, y] = (0, g, 0)
                else:
                    channel_pixels[x, y] = (0, 0, b)
        
        self.display_processed_image(channel_image)

    def reduce_image_on_canvas(self):
        if not self.original_image:
            messagebox.showwarning("Warning", "Please load an image first.")
            return

        try:
            new_width = int(self.entry_width.get())
            new_height = int(self.entry_height.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers for width and height.")
            return

        orig_width, orig_height = self.original_image.size
        if not (0 < new_width <= orig_width and 0 < new_height <= orig_height):
            messagebox.showerror("Invalid Input", "New dimensions must be smaller than the original.")
            return

        small_image = Image.new('RGB', (new_width, new_height))
        original_pixels = self.original_image.load()
        small_pixels = small_image.load()

        x_ratio = orig_width / new_width
        y_ratio = orig_height / new_height

        for y_new in range(new_height):
            for x_new in range(new_width):
                x_orig = int(x_new * x_ratio)
                y_orig = int(y_new * y_ratio)
                small_pixels[x_new, y_new] = original_pixels[x_orig, y_orig]

        canvas = Image.new('RGB', (orig_width, orig_height), 'black')
        canvas.paste(small_image, (0, 0))

        self.display_processed_image(canvas)

    def display_processed_image(self, pil_image):
        display_copy = pil_image.copy()
        display_copy.thumbnail((400, 400))
        
        self.tk_processed = ImageTk.PhotoImage(display_copy)
        self.lbl_processed_image.config(image=self.tk_processed, text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageProcessorApp(root)
    root.mainloop()