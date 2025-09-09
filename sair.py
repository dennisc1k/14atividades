import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Janela com Sair")
root.geometry("300x150")

ttk.Label(root, text="Clique em Sair para fechar o programa.").pack(pady=20)

btn_sair = ttk.Button(root, text="Sair", command=root.destroy)
btn_sair.pack(pady=10)

root.mainloop()