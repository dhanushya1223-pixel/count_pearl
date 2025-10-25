import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog
import sys

# --- HOUGH CIRCLE PARAMETERS (MODIFIED AGAIN) ---
DP = 1.2              
MIN_DIST = 20         
PARAM_1 = 70          # <<<--- KEY CHANGE: Lowered from 100 to 70 to find weaker edges
PARAM_2 = 25          # <<<--- Kept at 25 for good sensitivity
MIN_RADIUS = 8        
MAX_RADIUS = 35       
# ---------------------


def count_pearls(image_path):
    """
    Loads an image, processes it, and counts the pearls using Hough Circle Transform.
    """
    # 1. Load the image
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return

    # 2. Pre-processing
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Apply a Gaussian Blur to reduce noise
    gray_blurred = cv2.GaussianBlur(gray, (7, 7), 2) # Kept blur at (7, 7)

    # 3. Detect Circles
    # This is the core function. The parameters are crucial.
    circles = cv2.HoughCircles(
        gray_blurred,
        cv2.HOUGH_GRADIENT,
        dp=DP,
        minDist=MIN_DIST,
        param1=PARAM_1,
        param2=PARAM_2,
        minRadius=MIN_RADIUS,
        maxRadius=MAX_RADIUS
    )

    # 4. Count and Draw Results
    pearl_count = 0
    
    # Make a copy of the original image to draw on
    output_image = image.copy()

    if circles is not None:
        # Convert the (x, y, r) coordinates and radius to integers
        circles = np.round(circles[0, :]).astype("int")
        
        # Get the total count
        pearl_count = len(circles)
        
        # Loop over all detected circles
        for (x, y, r) in circles:
            # Draw the circle outline (green, 2 pixels thick)
            cv2.circle(output_image, (x, y), r, (0, 255, 0), 2)
            # Draw a small red dot at the center
            cv2.circle(output_image, (x, y), 2, (0, 0, 255), 3)

    # 5. Display the final image with the count
    text = f"Pearl Count: {pearl_count}"
    cv2.putText(
        output_image, 
        text, 
        (10, 30),  # Position (top-left corner)
        cv2.FONT_HERSHEY_SIMPLEX, 
        1,         # Font scale
        (0, 0, 255), # Color (Red)
        2          # Thickness
    )

    # Show the image in a new window
    print(f"Detected {pearl_count} pearls.")
    cv2.imshow("Detected Pearls", output_image)
    
    # Wait for the user to press a key
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# --- Main execution ---
if __name__ == "__main__":
    print("Initializing...")
    
    # Set up the root Tkinter window
    root = tk.Tk()
    root.withdraw() # Hide the small, empty root window

    print("Opening file dialog to select an image...")
    
    # Open the file selection dialog and get the path
    image_path = filedialog.askopenfilename(
        title="Select your pearl image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.tif *.tiff")]
    )

    # Check if the user selected a file or cancelled
    if not image_path:
        print("No image selected. Exiting program.")
        sys.exit() # Exit if user hits 'Cancel'
    
    # If a file was selected, run the analysis
    print(f"Processing image: {image_path}")
    count_pearls(image_path)