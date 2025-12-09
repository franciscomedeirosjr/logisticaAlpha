import csv
import os
# os é as funções do sistema operarional (operational system)

dados_fretes = "dados_fretes.csv"
dados_clientes = "dados_clientes.csv"
# dizendo o nome do arquivo

campo_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
# informar todos os campos do frete

# funções

# adicionar_registro_frete - segurança pro sistema
# abrir_o_formulario_do_frete - criar uma tela para add as infos
# salvar_o_frete - atualizar o csv
import tkinter as tk

def abrir_formulario_frete():
    popup_frete = tk.Toplevel()
    popup_frete.title("Adicionar Fretes")
    popup_frete.geometry("400x400")
    
    labels_fretes = ["Registro_frete","Origem","Destino","Cliente","Produto","Status"]
    fretes = {}
    
    # vou sequenciar campo com dados
    for campo_dados in labels_fretes:
    # para cada campo que o usuario digita
        tk.Label(popup_frete, text= campo_dados).pack(pady=5)
        # essa linha cria todos os textos para o usuário
        entrada_fretes = tk.Entry(popup_frete)
        # entry é o input (CAIXA DE TEXTO)
        entrada_fretes.pack()
        fretes[campo_dados] = entrada_fretes
        
    def salvar():
        dados = {campo_dados:fretes[campo_dados].get() for campo_dados in fretes}
        add_fretes(dados)
        # fechar automatico uma janela
        popup_frete.destroy()
        
    tk.Button(popup_frete, text="SALVAR", pady=5, command=salvar).pack(pady=5)
    tk.Button(popup_frete, text="LIMPAR", pady=5).pack()
    
def add_fretes(registro):
    #para manipular o arquivo
    arquivo = os.path.isfile(dados_fretes)
    
    # add valores
    # sempre que usamos o with open informamos:
    #1 - arquivo, 2 - modo, 3 - novas linhas, 4 - utf-8
    with open(dados_fretes, "a", newline="", encoding="utf-8") as arquivo_fretes:
        escrever = csv.DictWriter(arquivo_fretes, fieldnames=campo_fretes)
        
        #para adicionar os dados no csv
        escrever.writerow(registro)

# INICIO DOS CLIENTES

campo_clientes = ["Registro_cliente","Nome","Sobrenome","Cidade","Bairro","Status"]
# informar todos os campos do cliente

# funções

# adicionar_registro_cliente - segurança pro sistema
# abrir_o_formulario_do_cliente - criar uma tela para add as infos
# salvar_o_cliente - atualizar o csv
import tkinter as tk

def abrir_formulario_cliente():
    popup_cliente = tk.Toplevel()
    popup_cliente.title("Adicionar Clientes")
    popup_cliente.geometry("400x400")
    
    labels_clientes = ["Registro_cliente","Nome","Sobrenome","Cidade","Bairro","Status"]
    clientes = {}
    
    # vou sequenciar campo com dados
    for campo_dados in labels_clientes:
    # para cada campo que o usuario digita
        tk.Label(popup_cliente, text= campo_dados).pack(pady=5)
        # essa linha cria todos os textos para o usuário
        entrada_clientes = tk.Entry(popup_cliente)
        # entry é o input (CAIXA DE TEXTO)
        entrada_clientes.pack()
        clientes[campo_dados] = entrada_clientes
        
    def salvar():
        dados = {campo_dados:clientes[campo_dados].get() for campo_dados in clientes}
        add_clientes(dados)
        # fechar automatico uma janela
        popup_cliente.destroy()
        
    tk.Button(popup_cliente, text="SALVAR", pady=5, command=salvar).pack(pady=5)
    tk.Button(popup_cliente, text="LIMPAR", pady=5).pack()
    
def add_clientes(registro):
    #para manipular o arquivo
    arquivo = os.path.isfile(dados_clientes)
    
    # add valores
    # sempre que usamos o with open informamos:
    #1 - arquivo, 2 - modo, 3 - novas linhas, 4 - utf-8
    with open(dados_clientes, "a", newline="", encoding="utf-8") as arquivo_clientes:
        escrever = csv.DictWriter(arquivo_clientes, fieldnames=campo_clientes)
        
        #para adicionar os dados no csv
        escrever.writerow(registro)