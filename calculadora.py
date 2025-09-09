import tkinter as tk
from tkinter import ttk

def calcular_soma():
    try:
        num1 = float(entrada1.get())
        num2 = float(entrada2.get())
        resultado = num1 + num2
        label_resultado.config(text=f"Soma: {resultado}")
    except ValueError:
        label_resultado.config(text="Digite números válidos.")

root = tk.Tk()
root.title("Calculadora de Soma")
root.geometry("400x200")

ttk.Label(root, text="Digite o primeiro número:").pack(pady=5)
entrada1 = ttk.Entry(root)
entrada1.pack(pady=5)

ttk.Label(root, text="Digite o segundo número:").pack(pady=5)
entrada2 = ttk.Entry(root)
entrada2.pack(pady=5)

botao = ttk.Button(root, text="Calcular", command=calcular_soma)
botao.pack(pady=10)

label_resultado = ttk.Label(root, text="")
label_resultado.pack(pady =10)

root.mainloop()
