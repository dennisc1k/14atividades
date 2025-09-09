import tkinter as tk
from tkinter import ttk

def mudar_cor(cor):
    root.configure(bg=cor)

root = tk.Tk()
root.title("Mudar Cor de Fundo")
root.geometry("400x200")

frame_botoes = ttk.Frame(root)
frame_botoes.pack(pady=40)

btn_vermelho = ttk.Button(frame_botoes, text="Vermelho", command=lambda: mudar_cor("red"))
btn_vermelho.grid(row=0, column=0, padx=10)

btn_verde = ttk.Button(frame_botoes, text="Verde", command=lambda: mudar_cor("green"))
btn_verde.grid(row=0, column=1, padx=10)

btn_azul = ttk.Button(frame_botoes, text="Azul", command=lambda: mudar_cor("blue"))
btn_azul.grid(row=0, column=2, padx=10)

root.mainloop()