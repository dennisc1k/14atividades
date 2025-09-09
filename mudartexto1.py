import tkinter as tk
from tkinter import ttk

def bom_dia():
    label_msg.config(text="Bom dia!")

def boa_tarde():
    label_msg.config(text="Boa tarde!")

def boa_noite():
    label_msg.config(text="Boa noite!")

root = tk.Tk()
root.title("Saudações")
root.geometry("300x200")

label_msg = ttk.Label(root, text="Escolha uma saudação:")
label_msg.pack(pady=20)

frame_botoes = ttk.Frame(root)
frame_botoes.pack(pady=10)

btn_bom_dia = ttk.Button(frame_botoes, text="Bom dia", command=bom_dia)
btn_bom_dia.grid(row=0, column=0, padx=5)

btn_boa_tarde = ttk.Button(frame_botoes, text="Boa tarde", command=boa_tarde)
btn_boa_tarde.grid(row=0, column=1, padx=5)

btn_boa_noite = ttk.Button(frame_botoes, text="Boa noite", command=boa_noite)
btn_boa_noite.grid(row=0, column=2, padx=5)

root.mainloop()