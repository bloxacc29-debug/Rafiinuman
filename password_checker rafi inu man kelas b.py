import re
import tkinter as tk
from tkinter import ttk


def check_password(password: str) -> tuple[int, list[str]]:
    """Return a score from 0 to 5 and actionable improvement tips."""
    checks = {
        "Gunakan minimal 12 karakter.": len(password) >= 12,
        "Tambahkan huruf kecil.": bool(re.search(r"[a-z]", password)),
        "Tambahkan huruf besar.": bool(re.search(r"[A-Z]", password)),
        "Tambahkan angka.": bool(re.search(r"\d", password)),
        "Tambahkan simbol, misalnya !, @, atau #.": bool(re.search(r"[^A-Za-z0-9]", password)),
    }
    score = sum(checks.values())
    tips = [tip for tip, passed in checks.items() if not passed]
    if password and re.search(r"(.)\1{2,}", password):
        score = max(0, score - 1)
        tips.append("Hindari mengulang karakter yang sama berkali-kali.")
    if password and re.search(r"password|qwerty|123456|admin", password, re.I):
        score = max(0, score - 2)
        tips.append("Hindari kata sandi umum atau urutan yang mudah ditebak.")
    return score, tips


class PasswordChecker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Pengecek Kekuatan Kata Sandi")
        self.geometry("520x390")
        self.minsize(460, 350)
        self.configure(bg="#f4f6fb")

        style = ttk.Style(self)
        style.configure("TFrame", background="#f4f6fb")
        style.configure("TLabel", background="#f4f6fb", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 18, "bold"), foreground="#18213a")
        style.configure("Hint.TLabel", foreground="#59657d")
        style.configure("TButton", font=("Segoe UI", 10))

        frame = ttk.Frame(self, padding=26)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Password Strength Checker", style="Title.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Periksa kata sandi secara lokal di perangkat ini.", style="Hint.TLabel").pack(anchor="w", pady=(5, 20))

        ttk.Label(frame, text="Masukkan kata sandi").pack(anchor="w")
        row = ttk.Frame(frame)
        row.pack(fill="x", pady=(7, 16))
        self.password = tk.StringVar()
        self.entry = ttk.Entry(row, textvariable=self.password, show="•", font=("Segoe UI", 12))
        self.entry.pack(side="left", fill="x", expand=True, ipady=7)
        self.visible = tk.BooleanVar(value=False)
        ttk.Checkbutton(row, text="Tampilkan", variable=self.visible, command=self.toggle_visibility).pack(side="left", padx=(10, 0))
        self.entry.bind("<KeyRelease>", self.evaluate)

        self.strength = ttk.Label(frame, text="Kekuatan: —", font=("Segoe UI", 12, "bold"))
        self.strength.pack(anchor="w")
        self.bar = ttk.Progressbar(frame, maximum=5, mode="determinate")
        self.bar.pack(fill="x", pady=(8, 18))
        ttk.Label(frame, text="Saran perbaikan", font=("Segoe UI", 10, "bold")).pack(anchor="w")
        self.tips = tk.Listbox(frame, height=6, borderwidth=0, highlightthickness=0,
                               font=("Segoe UI", 10), bg="#ffffff", fg="#35415a",
                               activestyle="none")
        self.tips.pack(fill="both", expand=True, pady=(7, 0))
        self.entry.focus_set()

    def toggle_visibility(self):
        self.entry.configure(show="" if self.visible.get() else "•")

    def evaluate(self, _event=None):
        value = self.password.get()
        if not value:
            self.strength.configure(text="Kekuatan: —", foreground="#59657d")
            self.bar["value"] = 0
            self.tips.delete(0, tk.END)
            self.tips.insert(tk.END, "Mulai mengetik untuk melihat saran.")
            return
        score, tips = check_password(value)
        labels = [(1, "Sangat lemah", "#c0392b"), (2, "Lemah", "#e67e22"),
                  (3, "Cukup", "#d4a017"), (4, "Kuat", "#27864b"), (5, "Sangat kuat", "#147a5b")]
        label, color = next(((name, col) for threshold, name, col in labels if score <= threshold), ("Sangat kuat", "#147a5b"))
        self.strength.configure(text=f"Kekuatan: {label}", foreground=color)
        self.bar["value"] = score
        self.tips.delete(0, tk.END)
        for tip in (tips or ["Bagus! Kata sandi memenuhi semua pemeriksaan."]):
            self.tips.insert(tk.END, "✓  " + tip if not tips else "•  " + tip)


if __name__ == "__main__":
    app = PasswordChecker()
    app.mainloop()
