import tkinter as tk
from tkinter import ttk

contador = 0

def contar_cliques():
    global contador
    contador += 1
    label_resultado.config(text=f"Botão clicado {contador} vezes.")

root = tk.Tk()
root.title("Contador de Cliques")
root.geometry("720x480")

botao = ttk.Button(root, text="Clique aqui", command=contar_cliques)
botao.pack(pady=20)

label_resultado = ttk.Label(root, text="Botão clicado 0 vezes.")
label_resultado.pack(pady=10)

root.mainloop()