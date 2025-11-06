import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from datetime import datetime
import cv2 as cv
from PIL import Image, ImageTk
import numpy as np # Needed for initial placeholder

# --- GLOBAL CONFIGURATION ---
# Replace 'vtest.avi' with 0 for webcam, or your actual video file path
VIDEO_SOURCE = 0 
CAP = cv.VideoCapture(VIDEO_SOURCE)

# Ensure the video opened correctly
if not CAP.isOpened():
    print(f"Error: Could not open video source '{VIDEO_SOURCE}'.")
    # Using a placeholder function if video fails to open
    def update_frame():
        print("Video source not available.")
else:
    print(f"Video source '{VIDEO_SOURCE}' opened successfully.")

# --- VIDEO FEED CLASS ---

class VideoFeed:
    """Manages the video stream display within a Tkinter Label."""
    
    def __init__(self, container_frame, title, process_func):
        """
        Initializes the video display.
        
        Args:
            container_frame: The Tkinter frame where the video will be displayed.
            title: The title for the video quadrant.
            process_func: The function to process the frame (e.g., color, grayscale).
        """
        self.process_func = process_func
        
        # 1. Setup the Frame layout
        container_frame.grid_rowconfigure(1, weight=1)
        container_frame.grid_columnconfigure(0, weight=1)
        
        tk.Label(container_frame, text=title).grid(row=0, column=0, sticky="n", pady=(4,2))
        
        # 2. Create the Label for video display
        # Start with a small black placeholder image
        placeholder = np.zeros((240, 320, 3), dtype=np.uint8) 
        ph_img = ImageTk.PhotoImage(Image.fromarray(placeholder))
        
        self.video_label = tk.Label(container_frame, image=ph_img, bg="black")
        self.video_label.grid(row=1, column=0, sticky="nsew")
        self.video_label.img_tk = ph_img # Store reference

    def update_image(self, img_tk):
        """Updates the Tkinter Label with a new PhotoImage."""
        self.video_label.img_tk = img_tk # **Critical:** Keep a reference!
        self.video_label.config(image=img_tk)

# --- FRAME PROCESSING FUNCTIONS ---

def get_color_frame(frame):
    """Processes frame for Quadrant 1 (Color)."""
    # OpenCV uses BGR, convert to RGB for PIL/Tkinter
    cv_image_rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    return cv_image_rgb

def get_grayscale_frame(frame):
    """Processes frame for Quadrant 3 (Grayscale)."""
    # Convert to grayscale
    cv_image_gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    # Convert 1-channel grayscale to 3-channel (simulated) RGB for PIL/Tkinter
    cv_image_gray_rgb = cv.cvtColor(cv_image_gray, cv.COLOR_GRAY2RGB)
    return cv_image_gray_rgb

# --- TKINTER GUI SETUP ---

root = tk.Tk()
root.title("4 Quadrant GUI with OpenCV")
root.geometry("1920x1080")

# --- Grid Configuration ---
root.grid_rowconfigure(0, weight=1, uniform = "row")
root.grid_rowconfigure(1, weight=1, uniform = "row")
root.grid_columnconfigure(0, weight=1, uniform = "column")
root.grid_columnconfigure(1, weight=1, uniform = "column")

# --- Quadrant Frames ---
frame1 = tk.Frame(root, bg = "#3C3C3C", bd = 2, relief = "solid")
frame2 = tk.Frame(root, bg = "grey", bd = 2, relief = "solid")
frame3 = tk.Frame(root, bg = "#3C3C3C", bd = 2, relief = "solid")
frame4 = tk.Frame(root, bg = "grey", bd = 2, relief = "solid")

frame1.grid(row = 0, column = 0, sticky = "nsew")
frame2.grid(row = 0, column = 1, sticky = "nsew")
frame3.grid(row = 1, column = 0, sticky = "nsew")
frame4.grid(row = 1, column = 1, sticky = "nsew")

# --- Quadrant 1 (Top-Left): Color Video ---
video_feed_q1 = VideoFeed(frame1, "Quadrant 1: Color Video", get_color_frame)

# --- Quadrant 3 (Bottom-Left): Grayscale Video ---
video_feed_q3 = VideoFeed(frame3, "Quadrant 3: Grayscale Video", get_grayscale_frame)


# --- Quadrant 4: Console/Log Setup ---
def log(msg):
    """Logs a message to the Quadrant 4 ScrolledText widget."""
    clickTime = datetime.now().strftime("%H:%M:%S")
    log_text.insert("end", f"[{clickTime}] {msg}\n")
    log_text.see("end")

frame4.grid_rowconfigure(0, weight=0)
frame4.grid_rowconfigure(1, weight=1)
frame4.grid_columnconfigure(0, weight=1)
tk.Label(frame4, text="Quadrant 4: Console").grid(row=0, column=0, sticky="n", pady=(4,2))
log_text = ScrolledText(frame4, wrap="word", font=("Consolas", 12))
log_text.grid(row=1, column=0, sticky="nsew", padx=8, pady=8)


# --- Quadrant 2: Controls Setup (unchanged) ---
tk.Label(frame2, text="Quadrant 2: Controls").grid(row=0, column=0, columnspan=3, sticky="n", pady=(4,2))

forward = tk.Button(frame2, text="Forward", command=lambda: log("Forward"))
left = tk.Button(frame2, text="Left", command=lambda: log("Left"))
right = tk.Button(frame2, text="Right", command=lambda: log("Right"))
backward = tk.Button(frame2, text="Backward", command=lambda: log("Backward"))

forward.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)
left.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
right.grid(row=2, column=2, sticky="nsew", padx=10, pady=10)
backward.grid(row=3, column=1, sticky="nsew", padx=10, pady=10)

center = tk.Frame(frame2, bg="grey")
center.grid(row=2, column=1, sticky="nsew", padx=10, pady=10)
center.grid_columnconfigure(0, weight=1, uniform="cs")
center.grid_columnconfigure(1, weight=1, uniform="cs")

btn_start = tk.Button(center, text="Start", command=lambda: log("Start"))
btn_stop = tk.Button(center, text="Stop", command=lambda: log("Stop"))

btn_start.grid(row=0, column=0, sticky="nsew", padx=(0, 5), ipady=12)
btn_stop.grid( row=0, column=1, sticky="nsew", padx=(5, 0), ipady=12)

for r in range(4):
    frame2.grid_rowconfigure(r, weight= 1, uniform = "r")
for c in range(3):
    frame2.grid_columnconfigure(c, weight = 1, uniform = "c")
frame2.grid_rowconfigure(2, weight = 2)
frame2.grid_columnconfigure(1, weight = 2)


# --- VIDEO LOOP FUNCTION ---

def update_frame():
    """Reads frame, processes it for both quadrants, and schedules the next update."""
    
    if not CAP.isOpened():
        log("Video source closed or unavailable. Stopping video loop.")
        return # Stop the recursion if the video is not open

    ret, frame = CAP.read()

    if ret:
        # Get dimensions of the frame (used for consistent resizing)
        h, w, _ = frame.shape
        
        # 1. Process for Quadrant 1 (Color)
        img_q1 = video_feed_q1.process_func(frame)
        
        # 2. Process for Quadrant 3 (Grayscale)
        img_q3 = video_feed_q3.process_func(frame)
        
        # Determine the size of the display area in Q1 and Q3
        # We need the current size of the Label widget to resize the image correctly
        q1_w = video_feed_q1.video_label.winfo_width()
        q1_h = video_feed_q1.video_label.winfo_height()

        if q1_w > 0 and q1_h > 0:
            # Resize image to fit the container while maintaining aspect ratio
            aspect_ratio = w / h
            if (q1_w / q1_h) > aspect_ratio: # Container is wider than image
                display_h = q1_h
                display_w = int(q1_h * aspect_ratio)
            else: # Container is taller or equal
                display_w = q1_w
                display_h = int(q1_w / aspect_ratio)

            # Resize the PIL image
            pil_img_q1 = Image.fromarray(img_q1).resize((display_w, display_h), Image.LANCZOS)
            pil_img_q3 = Image.fromarray(img_q3).resize((display_w, display_h), Image.LANCZOS)
            
            # Convert to PhotoImage and update the respective Labels
            img_tk_q1 = ImageTk.PhotoImage(image=pil_img_q1)
            video_feed_q1.update_image(img_tk_q1)

            img_tk_q3 = ImageTk.PhotoImage(image=pil_img_q3)
            video_feed_q3.update_image(img_tk_q3)

        # Schedule the next frame update (e.g., every 15ms for ~60 FPS)
        root.after(15, update_frame)
    else:
        # Stream has ended
        log("Video stream ended. Releasing resources.")
        CAP.release()

# --- CLEANUP AND START ---

def on_closing():
    """Cleanup function to run when the window is closed."""
    log("Closing application and releasing video resource.")
    if CAP.isOpened():
        CAP.release()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)

# Start the video loop after the GUI is set up
root.after(100, update_frame)

root.mainloop()
