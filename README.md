# ascii_converter
# ASCII Image Converter

A desktop GUI application built with Python, CustomTkinter, and OpenCV that converts images into ASCII art with configurable width and live preview in a dark interface.
![Uploading image.png…]()


---

## Features

* **Image File Picker**-select images (`PNG`, `JPG`, `BMP`, and other formats supported by OpenCV) via a native file dialog.
* **Custom Output Width**-set the target width in characters (defaults to `100`) with safe fallback handling for invalid input.
* **Aspect Ratio Correction**-scales height proportionally using a `0.48` factor to account for character cell proportions.
* **Dark GUI Preview**-renders ASCII art inside a `CTkTextbox` using a monospace font (`Consolas`) with line wrapping disabled (`wrap="none"`).
* **Standalone Executable Support**-can be packaged into a single `.exe` file with PyInstaller.

---

## Tech Stack

* **Python 3.15**
* **CustomTkinter**-modern graphical user interface
* **OpenCV (`cv2`)**-grayscale loading and image resizing
* **Tkinter (`filedialog`)**-file selection dialog
* **PyInstaller**-`.exe` packaging

---

## Installation and Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Uteipo/ascii-converter.git](https://github.com/Uteipo/ascii-converter.git)
   cd ascii-converter
This is a program that converts any of your images into an ASCII image.
