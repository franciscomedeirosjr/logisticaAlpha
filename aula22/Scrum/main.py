import tkinter as tk
# tk inter é uma biblioteca de interface gráfica para python
from tkinter import ttk
# o ttk é os widgets do pytohn (coisas que posso interagir)
from funcoes import *
# vamos criar a nossa tela
root =tk.Tk()
# cria a tela principal do sistema
root.title("Projeto scrum - logistica")
#criar o tamanho da tela ("largura x altura")
root.geometry("500x500")

# --- CABECALHO ---
cabecalho = ttk.Label(
    # qual tela ele vai
    root,
    # Qual a informação
    text = "Logistica Alpha",
    # qual a fonte
    font=("Arial", 20, "bold")
)
# atribuir na tela
cabecalho.pack(pady=20)
# --- FIM CABECALHO

# --- INFORMAÇÃO ---
subtitle = ttk.Label(
    # qual tela ele vai
    root,
    # Qual a informação
    text = "Frete mais rápido é aqui!",
    # qual a fonte
    font=("Arial", 10, "italic")
)
# atribuir na tela
subtitle.pack(pady=5)

# --- FIM DA INFORMAÇÃO

# --- criara área dos botões (é tipo uma div do html)
tela_btn = ttk.Frame(root)
#criei um espaço para botoes e coloquei na tela principal (root)
tela_btn.pack(pady=5)

# -- criar os botoes
# ttk.Button (ONDE, TEXTo)
btn_ver_frete = ttk.Button(tela_btn, text="Ver Fretes")
btn_add_frete = ttk.Button(tela_btn, text="ADD Fretes", command=abrir_formulario_frete)
btn_ver_cliente = ttk.Button(tela_btn, text="Ver Clientes")
btn_add_cliente = ttk.Button(tela_btn, text="ADD Clientes", command=abrir_formulario_cliente)

# -- exibir os btns
# para ver os btn eu crio uma tabela e falo qual linha e qual coluna vai exibir
btn_ver_frete.grid(row= 0, column=0, pady=5, padx=5)
btn_add_frete.grid(row= 1, column=0, pady=5, padx=5)
btn_ver_cliente.grid(row=0, column=1, pady=5, padx=5)
btn_add_cliente.grid(row=1, column=1, pady=5, padx=5)

#para ver a tela
root.mainloop()