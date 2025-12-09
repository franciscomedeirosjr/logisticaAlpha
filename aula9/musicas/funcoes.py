# para eu ler uma base de dados
# preciso importar o módulo que lê
import csv

# agora eu vou dizer onde esta o arquivo que vou ler
# digo o caminho (path) do arquivo

caminho_arquivo = "aula9/musicas/assets/musicas.csv"

#sempre que eu quero criar uma função eu coloco
# a instrução "def" + "nome da função():"
def ler_musicas():
    print("----- LISTA DE MUSICAS -----")
    try:
        #o comando try serve para o sistema
        #tentar executar uma ou mais intruções
        #se der certo ok, mas se nao der certo
        #ele exibe uma mensagem de erro
        with open(caminho_arquivo,"r",encoding="utf-8") as arquivo_musica:
            #o comando whit open permite que eu abra algo
            #mas para isso devo informar
            # 1 - onde esta
            # 2 - o modo de abertura (ler - r; adicionar - a,
            #reescrever - w)
            # 3 - NAO OBRIGATORIO - colocar como quer ler (codificacao - ex utf-8)
            # e depois da um apelido para instrução
            leitor = csv.reader(arquivo_musica)
            #chamei um leitor para o sistema
            #que lê csv e adicionei o método reader para ler o arquivo
            next(leitor)
            # o comando next é para pular a primeira linha do arquivo
            
            # agora quero exibir linha por linha do que o leitor viu
            for cada_linha in leitor:
                if cada_linha:
                    titulo,artista,ano,genero,duracao_segundos = cada_linha
                    # tenho que falar todos os cabeçalhos do meu arquivo
                    print("Titulo", titulo, "Artista",artista,"ano", ano, "Genero", genero)

    except FileNotFoundError:
        print("erro")