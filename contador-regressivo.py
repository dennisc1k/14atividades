import tkinter as tk
from tkinter import ttk

def iniciar_contagem():
    contar(10)

def contar(valor):
    label_contador.config(text=str(valor))
    if valor > 0:
        root.after(1000, contar, valor - 1)
    else:
        label_contador.config(text="Tempo esgotado!")

root = tk.Tk()
root.title("Contador Regressivo")
root.geometry("300x150")

label_contador = ttk.Label(root, text="10", font=("Arial", 32))
label_contador.pack(pady=30)

btn_iniciar = ttk.Button(root, text="Iniciar Contagem", command=iniciar_contagem)
btn_iniciar.pack()
btn_iniciar.pack(pady=10)

root.mainloop()