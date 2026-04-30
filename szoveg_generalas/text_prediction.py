import tkinter as tk
from tkinter import ttk
from keras.models import load_model # tensorflow==2.20.0
import numpy as np
import os
import json

alexa_model_path = os.path.join(os.path.dirname(__file__), "alexa_speech.keras")
hamlet_model_path = os.path.join(os.path.dirname(__file__), "hamlet_speech.keras")
hamlet_vocab_path = os.path.join(os.path.dirname(__file__), "hamlet_speech_vocab.json")
alexa_vocab_path = os.path.join(os.path.dirname(__file__), "alexa_speech_vocab.json")

model_alexa = load_model(alexa_model_path)
model_hamlet = load_model(hamlet_model_path)

with open(hamlet_vocab_path, "r", encoding="utf-8") as f:
    hamlet_index_word = json.load(f)
    hamlet_index_word = {int(k): v for k, v in hamlet_index_word.items()}
    hamlet_word_index = {v: k for k, v in hamlet_index_word.items()}

with open(alexa_vocab_path, "r", encoding="utf-8") as f:
    alexa_word_index = json.load(f)
    alexa_index_word = {int(v): k for k, v in alexa_word_index.items()}

def tokenize_text(text: str, word_index):
    tokens = []
    for word in text.split(' '):
        if word in word_index:
            tokens.append(word_index[word])
    while len(tokens) < 14:
        tokens.insert(0, 0)
    if len(tokens) > 14:
        tokens = tokens[-14:]
    return np.array(tokens)

def process_model_output(output, index_word): # [0.231, 0.121, 0.0000121, 0, 0, 0, 0.89221....]
    top_3_tokens = []
    while len(top_3_tokens) < 3:
        token = np.argmax(output)
        output[token] = -1
        top_3_tokens.append(token)
    return [index_word[t] for t in top_3_tokens]



# --- fő ablak ---
root = tk.Tk()
root.title("Simple GUI")
root.geometry("600x400")

# --- model választó ---
model_var = tk.StringVar(value="hamlet")
models = ["alexa", "hamlet"]
dropdown = ttk.Combobox(root, textvariable=model_var, values=models)
dropdown.pack(pady=5)

# --- textbox ---
text = tk.Text(root, height=10, font=("Arial", 14))
text.pack(fill="both", expand=True, padx=10, pady=10)

# --- gombok ---
buttons = []
button_texts = ["A", "B", "C"]


# Akkor fut le amikor írunk a textboxba
def update_buttons(event=None):
    content = text.get("1.0", "end").strip()

    if model_var.get() == "hamlet":
        tokenized = tokenize_text(content, hamlet_word_index)
        output = model_hamlet.predict(tokenized.reshape(1, -1), verbose=0)
        top3 = process_model_output(output[0], hamlet_index_word)
    elif model_var.get() == "alexa":
        tokenized = tokenize_text(content, alexa_word_index)
        output = model_alexa.predict(tokenized.reshape(1, -1), verbose=0)
        top3 = process_model_output(output[0], alexa_index_word)
    button_texts = top3[:]

    for i, btn in enumerate(buttons):
        btn.config(text=f"{button_texts[i]}")

def add_text_old(index):
    text.insert("end", " " + button_texts[index])

def add_text(btn):
    text.insert("end", " " + btn["text"])
    update_buttons()

for i in range(3):
    btn = tk.Button(root, text=button_texts[i])
    btn.config(command=lambda b=btn: add_text(b))
    btn.pack(side="left", expand=True, fill="x", padx=5, pady=5)
    buttons.append(btn)

# --- esemény figyelés (szöveg módosítás) ---
text.bind("<KeyRelease>", update_buttons)

root.mainloop()