import tkinter as tk
from tkinter import ttk

# --- fő ablak ---
root = tk.Tk()
root.title("Simple GUI")
root.geometry("600x400")

# --- model választó ---
model_var = tk.StringVar(value="model_1")
models = ["model_1", "model_2", "model_3"]
dropdown = ttk.Combobox(root, textvariable=model_var, values=models)
dropdown.pack(pady=5)

# --- textbox ---
text = tk.Text(root, height=10, font=("Arial", 14))
text.pack(fill="both", expand=True, padx=10, pady=10)

# --- gombok ---
buttons = []
button_texts = ["A", "B", "C"]

def update_buttons(event=None):
    content = text.get("1.0", "end").strip()
    for i, btn in enumerate(buttons):
        btn.config(text=f"{button_texts[i]} ({len(content)})")

def add_text(txt):
    text.insert("end", " " + txt)

for i in range(3):
    btn = tk.Button(root, text=button_texts[i],
                    command=lambda t=button_texts[i]: add_text(t))
    btn.pack(side="left", expand=True, fill="x", padx=5, pady=5)
    buttons.append(btn)

# --- esemény figyelés (szöveg módosítás) ---
text.bind("<KeyRelease>", update_buttons)

root.mainloop()