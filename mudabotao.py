import tkinter as tk
from tkinter import ttk

def mudar_texto():
   
 label.config(text="Botão clicado!")

root = tk.Tk()
root.title("Exemplo de Botão")

label = ttk.Label(root, text="Clique no botão.")
label.pack(padx=10, pady=20)

botao = ttk.Button(root, text="Clique aqui", command=mudar_texto)
botao.pack(pady=10)

root.mainloop()