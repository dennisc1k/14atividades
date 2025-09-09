import tkinter as tk
from tkinter import ttk

def mostrar_nome():
    nome = entrada_nome.get()
    label_resultado.config(text=f"Olá, {nome}.")

root = tk.Tk()
root.title("Saudação")
root.geometry("400x200")

ttk.Label(root, text="Digite seu nome:").pack(pady=10)
entrada_nome = ttk.Entry(root)
entrada_nome.pack(pady=5)

botao = ttk.Button(root, text="Enviar", command=mostrar_nome)
botao.pack(pady=10)

label_resultado = ttk.Label(root, text="")
label_resultado.pack(pady=10)

root.mainloop()
