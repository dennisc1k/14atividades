import tkinter as tk
from tkinter import ttk

def verificar_login():
    usuario = entrada_usuario.get()
    senha = entrada_senha.get()
    if usuario == "admin" and senha == "123":
        label_resultado.config(text="Acesso permitido.", foreground="green")
    else:
        label_resultado.config(text="Acesso negado.", foreground="red")

root = tk.Tk()
root.title("Tela de Login")
root.geometry("350x200")

ttk.Label(root, text="Usuário:").pack(pady=5)
entrada_usuario = ttk.Entry(root)
entrada_usuario.pack(pady=5)

ttk.Label(root, text="Senha:").pack(pady=5)
entrada_senha = ttk.Entry(root, show="*")
entrada_senha.pack(pady=5)

botao = ttk.Button(root, text="Entrar", command=verificar_login)
botao.pack(pady=10)

label_resultado = ttk.Label(root, text="")
label_resultado.pack(pady=10) 

root.mainloop()