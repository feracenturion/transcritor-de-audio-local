import customtkinter as ctk
from tkinter import filedialog
import whisper
import threading
import os
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Transcritor de Áudio")
        self.geometry("500x350")

        self.arquivo = None

        self.label = ctk.CTkLabel(self, text="Selecione um áudio", font=("Arial", 14))
        self.label.pack(pady=15)

        self.btn_selecionar = ctk.CTkButton(self, text="Selecionar Áudio", command=self.selecionar_arquivo)
        self.btn_selecionar.pack(pady=5)

        self.btn_transcrever = ctk.CTkButton(self, text="Transcrever", command=self.transcrever)
        self.btn_transcrever.pack(pady=5)

        self.status = ctk.CTkLabel(self, text="", font=("Arial", 12))
        self.status.pack(pady=10)

        self.textbox = ctk.CTkTextbox(self, width=450, height=180)
        self.textbox.pack(pady=10)

    def selecionar_arquivo(self):
        self.arquivo = filedialog.askopenfilename(filetypes=[("Áudio", "*.mp3 *.wav *.m4a")])
        if self.arquivo:
            self.label.configure(text=os.path.basename(self.arquivo))

    def transcrever(self):
        if not self.arquivo:
            self.status.configure(text="Selecione um arquivo primeiro!")
            return

        self.status.configure(text="Transcrevendo...")
        threading.Thread(target=self.processar).start()

    def gerar_nome_unico(self, caminho_base):
        base, ext = os.path.splitext(caminho_base)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"{base}_{timestamp}.txt"

    def processar(self):
        model = whisper.load_model("base")
        resultado = model.transcribe(self.arquivo)

        texto = resultado["text"]

        self.textbox.delete("0.0", "end")
        self.textbox.insert("0.0", texto)

        # Gera nome único para não sobrescrever
        caminho_saida = self.gerar_nome_unico(self.arquivo)

        with open(caminho_saida, "w", encoding="utf-8") as f:
            f.write(texto)

        self.status.configure(text="Concluído! Arquivo salvo sem sobrescrever.")

if __name__ == "__main__":
    app = App()
    app.mainloop()
