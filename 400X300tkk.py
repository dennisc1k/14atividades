import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Janela Redimensionável")
root.geometry("400x300")  

label = ttk.Label(root, text=" Bem-vindo ao curso de Desenvolvimento Desktop!!")
label.pack(padx=10, pady=10)


root.mainloop() 