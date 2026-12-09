import cv2
import customtkinter as ctk
from tkinter import filedialog
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme('blue')
app = ctk.CTk()
app.title('Ascii_converter')
app.geometry('1000x650')
def convert_to_ascii(image_path, new_width=100):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        return "Ошибка загрузки"
    height, width = img.shape
    new_height = int(height * (new_width / width) * 0.48)
    resized = cv2.resize(img, (new_width, new_height))
    chars = "@%#*+=-:. "
    r_height, r_width = resized.shape
    lines = []
    for r in range(r_height):
        row_str = ""
        for c in range(r_width):
            pixel = resized[r, c]
            idx = int(pixel / 256 * len(chars))
            row_str += chars[idx]
        lines.append(row_str)
    return "\n".join(lines)
if __name__ == "__main__":
    print(convert_to_ascii("cat.png", 100))
title_label = ctk.CTkLabel(app, text="Добро пожаловать в ASCII Converter", font=("Segoe UI", 20, "bold"))
title_label.pack(pady=(12, 6))
def choose_image(): 
    path = filedialog.askopenfilename()
    if not path: return
    try:
        width = int(width_entry.get())
    except ValueError:
        width = 100
    art = convert_to_ascii(path, width)
    textbox.delete("1.0", "end")
    textbox.insert("1.0", art)
title_label = ctk.CTkButton(app, text="Выбрать картинку", command=choose_image)
title_label.pack(pady=6)
textbox = ctk.CTkTextbox(app, font=("Consolas", 8), wrap="none")
textbox.pack(fill="both", expand=True, padx=12, pady=10)
width_entry = ctk.CTkEntry(app, width=100)
width_entry.pack(pady=4)
width_entry.insert(0, "100")

app.mainloop()