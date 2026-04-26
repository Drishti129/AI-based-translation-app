import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator

def perform_translation():
    text_to_translate = input_text.get("1.0", tk.END).strip()
    target_lang = lang_map[lang_combo.get()]
    
    if not text_to_translate:
        messagebox.showwarning("Input Error", "Please enter some text to translate.")
        return

    try:
        # Using GoogleTranslator (AI-powered neural machine translation)
        translated = GoogleTranslator(source='auto', target=target_lang).translate(text_to_translate)
        
        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
        output_text.config(state=tk.DISABLED)
    except Exception as e:
        messagebox.showerror("Translation Error", f"Something went wrong: {e}")

# Mapping friendly names to ISO codes
lang_map = {
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Chinese (Simplified)": "zh-CN",
    "Hindi": "hi",
    "Japanese": "ja"
}

# UI Setup
root = tk.Tk()
root.title("AI Language Translator")
root.geometry("500x550")

# Input Section
tk.Label(root, text="Enter Text:", font=("Arial", 12, "bold")).pack(pady=5)
input_text = tk.Text(root, height=8, font=("Arial", 11))
input_text.pack(padx=20, pady=5, fill=tk.BOTH)

# Language Selection
tk.Label(root, text="Select Target Language:", font=("Arial", 10)).pack(pady=5)
lang_combo = ttk.Combobox(root, values=list(lang_map.keys()), state="readonly")
lang_combo.current(1) # Default to Spanish
lang_combo.pack(pady=5)

# Translate Button
translate_btn = tk.Button(root, text="Translate Now", bg="#4CAF50", fg="white", 
                          font=("Arial", 12, "bold"), command=perform_translation)
translate_btn.pack(pady=15)

# Output Section
tk.Label(root, text="Translation:", font=("Arial", 12, "bold")).pack(pady=5)
output_text = tk.Text(root, height=8, font=("Arial", 11), bg="#f0f0f0", state=tk.DISABLED)
output_text.pack(padx=20, pady=5, fill=tk.BOTH)

root.mainloop()