import tkinter as tk
from tkinter import ttk
import pyttsx3

# Initialize the TTS engine
engine = pyttsx3.init()

def speak():
    text = text_entry.get("1.0", tk.END).strip()
    if text:
        engine.say(text)
        engine.runAndWait()
# Main window
root = tk.Tk()
root.title("Text to Speech Converter")
root.geometry("750x500")
root.resizable(False, False)
root.configure(bg="light blue")
# Style configuration
style = ttk.Style()
style.configure("TButton", font=("Segoe UI", 12, "bold"), foreground="black", background="slate blue")
style.map("TButton",
          background=[('active', 'dark slate blue')],
          foreground=[('active', 'white')])
# Frame for content
frame = tk.Frame(root, bg="light blue", bd=0, highlightthickness=0)
frame.place(relx=0.5, rely=0.5, anchor="center", width=780, height=470)
# Heading label
heading = tk.Label(frame, text="Text to Speech Converter",
                   font=("Segoe UI", 18, "bold"), bg="white", fg="dark gray")
heading.pack(pady=(20, 10))
# Text input area
text_entry = tk.Text(frame, height=8, width=58, font=("Calibri", 12), wrap="word", bd=2, relief="solid")
text_entry.pack(pady=(10, 20))
# Speak button
speak_button = ttk.Button(frame, text="🔊 Speak", command=speak)
speak_button.pack(pady=(0, 15))
# Footer label
footer = tk.Label(root, text="Thank You jarvis", font=("Arial", 9), bg="light blue", fg="dark gray")
footer.pack(side="bottom", pady=10)
# Run the app
root.mainloop()
