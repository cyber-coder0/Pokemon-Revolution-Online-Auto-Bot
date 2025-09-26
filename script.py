import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import random
import keyboard

class PROAutoBot:
    def __init__(self, root):
        self.root = root
        self.root.title("Pokémon Revolution Online – Auto Bot")
        self.root.geometry("480x400")
        self.root.configure(bg="#2c2f33")
        self.running = False

        # Style
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", background="#2c2f33", foreground="#ffffff", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10), padding=6)
        style.configure("TCheckbutton", background="#2c2f33", foreground="#ffffff", font=("Segoe UI", 10))
        style.configure("Horizontal.TScale", background="#2c2f33")

        # Überschrift
        ttk.Label(root, text="🎮 Pokémon Revolution Online – Auto Bot", font=("Segoe UI", 14, "bold")).pack(pady=10)

        # Tastenfolge
        ttk.Label(root, text="Tastenfolge (z.B. w,a,s,d):").pack()
        self.keys_entry = ttk.Entry(root, width=40)
        self.keys_entry.pack(pady=5)

        # Fixer Delay
        ttk.Label(root, text="Fixer Delay (Sekunden):").pack()
        self.delay_entry = ttk.Entry(root, width=10)
        self.delay_entry.pack(pady=5)

        # Humanoid-Modus
        self.humanoid_var = tk.BooleanVar()
        ttk.Checkbutton(root, text="Humanoider Modus (zufälliger Delay)", variable=self.humanoid_var).pack(pady=5)

        # Max Zufallsdelay
        ttk.Label(root, text="Max Zufallsdelay (ms):").pack()
        self.random_delay_slider = ttk.Scale(root, from_=100, to=1000, orient=tk.HORIZONTAL)
        self.random_delay_slider.set(500)
        self.random_delay_slider.pack(pady=5)

        # Buttons
        ttk.Button(root, text="▶ Start", command=self.start_bot).pack(pady=10)
        ttk.Button(root, text="⏹ Stop", command=self.stop_bot).pack()

    def start_bot(self):
        keys = self.keys_entry.get().split(",")
        try:
            delay = float(self.delay_entry.get())
        except ValueError:
            messagebox.showerror("Fehler", "Ungültiger Delay-Wert.")
            return

        self.running = True
        threading.Thread(target=self.run_bot, args=(keys, delay), daemon=True).start()

    def stop_bot(self):
        self.running = False

    def run_bot(self, keys, delay):
        while self.running:
            for key in keys:
                if not self.running:
                    break
                keyboard.press_and_release(key.strip())
                if self.humanoid_var.get():
                    max_ms = self.random_delay_slider.get()
                    actual_delay = random.uniform(max_ms * 0.5, max_ms) / 1000
                else:
                    actual_delay = delay
                time.sleep(actual_delay)

# Start GUI
if __name__ == "__main__":
    root = tk.Tk()
    app = PROAutoBot(root)
    root.mainloop()