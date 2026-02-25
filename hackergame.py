import customtkinter as ctk
import random
import base64
from tkinter import messagebox

DESCRIPTIONS = {
    "CAESAR": "Сдвиг: отсчитай 3 буквы НАЗАД (D->A, E->B).",
    "XOR": "Побитовый шифр. Ищи повторы в коде!",
    "VIGENERE": "Ключ LOCK меняет сдвиг каждой буквы."
}

def caesar_enc(text, shift=3):
    return "".join([chr((ord(c) - 65 + shift) % 26 + 65) if 'A' <= c <= 'Z' else c for c in text.upper()])

def xor_enc(text, key="KEY"):
    xor_res = "".join(chr(ord(c) ^ ord(key[i % len(key)])) for i, c in enumerate(text))
    return base64.b64encode(xor_res.encode()).decode()

def vigenere_enc(text, key="LOCK"):
    res = ""
    key = key.upper()
    for i, char in enumerate(text.upper()):
        if 'A' <= char <= 'Z':
            shift = ord(key[i % len(key)]) - 65
            res += chr((ord(char) - 65 + shift) % 26 + 65)
        else: res += char
    return res

class CryptoHackerGame(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("CryptoHacker v1.9")
        self.geometry("600x780")
        self.configure(fg_color="#0F172A") 

        self.score = 0
        self.reward = 100
        self.time_left = 1.0
        self.current_method = ""
        self.encrypted_text = ""
        self.target_text = ""
        self.timer_loop = None

        self.setup_ui()
        self.new_round()

    def setup_ui(self):
        ctk.CTkLabel(self, text="CRYPTO HACKER", font=("Segoe UI", 28, "bold"), text_color="#38BDF8").pack(pady=20)

        self.info_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.info_frame.pack(pady=10, padx=50, fill="x")

        self.card_score = ctk.CTkFrame(self.info_frame, corner_radius=15, fg_color="#1E293B", height=60)
        self.card_score.pack(side="left", padx=10, expand=True, fill="x")
        self.label_score = ctk.CTkLabel(self.card_score, text=f"XP: {self.score}", font=("Segoe UI", 16, "bold"), text_color="#10B981")
        self.label_score.place(relx=0.5, rely=0.5, anchor="center")

        self.card_reward = ctk.CTkFrame(self.info_frame, corner_radius=15, fg_color="#1E293B", height=60)
        self.card_reward.pack(side="right", padx=10, expand=True, fill="x")
        self.label_reward = ctk.CTkLabel(self.card_reward, text=f"REWARD: +{self.reward}", font=("Segoe UI", 16, "bold"), text_color="#FACC15")
        self.label_reward.place(relx=0.5, rely=0.5, anchor="center")

        self.terminal_card = ctk.CTkFrame(self, corner_radius=25, fg_color="#000000", border_width=2, border_color="#334155")
        self.terminal_card.pack(pady=20, padx=40, fill="both", expand=True)

        self.label_method = ctk.CTkLabel(self.terminal_card, text="АНАЛИЗ...", font=("Segoe UI", 13, "underline"), text_color="#94A3B8", cursor="hand2")
        self.label_method.pack(pady=(15, 5))
        self.label_method.bind("<Enter>", self.show_help)
        self.label_method.bind("<Leave>", self.hide_help)

        self.text_display = ctk.CTkTextbox(self.terminal_card, width=400, height=80, font=("Consolas", 24), text_color="#10B981", fg_color="transparent")
        self.text_display.pack(pady=10, padx=20)

        self.fuse_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.fuse_frame.pack(pady=20)
        
        self.progress_bar = ctk.CTkProgressBar(self.fuse_frame, width=350, height=12, progress_color="#FB923C", fg_color="#334155")
        self.progress_bar.set(1.0)
        self.progress_bar.pack(side="left", padx=10)
        
        self.dynamite_bg = ctk.CTkFrame(self.fuse_frame, width=50, height=50, corner_radius=25, fg_color="#1E293B")
        self.dynamite_bg.pack(side="left")
        self.dynamite_bg.pack_propagate(False)
        self.dynamite_label = ctk.CTkLabel(self.dynamite_bg, text="🧨", font=("Segoe UI", 28))
        self.dynamite_label.place(relx=0.5, rely=0.5, anchor="center")

        self.entry_answer = ctk.CTkEntry(self, width=400, height=55, corner_radius=15, placeholder_text="ДЕШИФРОВКА...", font=("Segoe UI", 16), justify="center")
        self.entry_answer.pack(pady=10)
        self.entry_answer.bind("<Return>", lambda e: self.check_answer())

        self.btn_crack = ctk.CTkButton(self, text="ВЗЛОМАТЬ", font=("Segoe UI", 16, "bold"), width=300, height=50, corner_radius=15, command=self.check_answer)
        self.btn_crack.pack(pady=10)

    def show_help(self, e):
        desc = DESCRIPTIONS.get(self.current_method, "")
        self.text_display.delete("1.0", "end")
        self.text_display.insert("1.0", f"HINT: {desc}")
        self.text_display.configure(text_color="#F59E0B")

    def hide_help(self, e):
        self.text_display.delete("1.0", "end")
        self.text_display.insert("1.0", f"> {self.encrypted_text}")
        self.text_display.configure(text_color="#10B981")

    def new_round(self):
        words = ["UPLOAD", "ACCESS", "SERVER", "SYSTEM", "KERNEL", "BINARY"]
        self.target_text = random.choice(words)
        self.current_method = random.choice(["CAESAR", "XOR", "VIGENERE"])
        
        if self.current_method == "CAESAR": self.encrypted_text = caesar_enc(self.target_text)
        elif self.current_method == "XOR": self.encrypted_text = xor_enc(self.target_text)
        else: self.encrypted_text = vigenere_enc(self.target_text)

        self.label_method.configure(text=f"МЕТОД: {self.current_method} (НАВЕДИ ДЛЯ ПОМОЩИ)")
        self.hide_help(None)
        self.entry_answer.delete(0, "end")
        self.time_left = 1.0
        self.reward = random.randint(100, 250)
        
        # Теперь self.label_reward точно существует
        self.label_reward.configure(text=f"REWARD: +{self.reward}")
        
        if self.timer_loop: self.after_cancel(self.timer_loop)
        self.update_timer()

    def update_timer(self):
        if self.time_left > 0:
            self.time_left -= 0.003
            self.progress_bar.set(self.time_left)
            
            if self.time_left < 0.3:
                self.progress_bar.configure(progress_color="#EF4444")
                self.dynamite_bg.configure(fg_color="#451a1a")
                self.dynamite_label.configure(text="🔥")
            else:
                self.progress_bar.configure(progress_color="#FB923C")
                self.dynamite_bg.configure(fg_color="#1E293B")
                self.dynamite_label.configure(text="🧨")
            
            self.timer_loop = self.after(100, self.update_timer)
        else:
            self.dynamite_label.configure(text="💥")
            messagebox.showwarning("BOOM!", "ФИТИЛЬ ДОГОРЕЛ!")
            self.score = 0
            self.label_score.configure(text=f"XP: {self.score}")
            self.new_round()

    def check_answer(self):
        if self.entry_answer.get().upper() == self.target_text:
            self.score += self.reward
            self.label_score.configure(text=f"XP: {self.score}")
            self.new_round()
        else:
            self.entry_answer.configure(border_color="#EF4444")
            self.after(400, lambda: self.entry_answer.configure(border_color="#334155"))

if __name__ == "__main__":
    app = CryptoHackerGame()
    app.mainloop()