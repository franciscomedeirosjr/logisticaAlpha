# abertura do sistema 
print("Bem vindo a aula de python, vamos aprender a trabalhar com variaveis")

nome_usuario = "Leandro"
senha_usuario = 123

print("usuario",nome_usuario,"senha",senha_usuario)

#atividade 1
#criando uma persona

print("Vamos criar uma persona?")

#criar as variaveis
nome_persona = input("Informe o nome da persona")
# se eu uso o input apenas, a informação armazenada na variavel é um texto

idade_persona = int(input("Qual sua idade?"))
#ao combinar o comando int com o comando input - int(input()) - eu armazeno uma resposta com um numero inteiro

altura_persona = float(input("Informe sua altura"))
##ao combinar o comando float com o comando input - flaot(input()) - eu armazeno a resposta como um numero decimal

#três tipos de dados (datas types)
#str - para textos(não precisa colcoar ele)
#int para numero inteiros
#float - para numeros decimais

print("Olá",nome_persona,"você tem",idade_persona,"anos",altura_persona,"metros de altura")

falta_100 = 100 - idade_persona

print(nome_persona,"Falta",falta_100,"para chegar aos 100 anos de idade")

print(type(falta_100))
#type descobre a classe do dado

falta_100_txt = str(falta_100)
print(type(falta_100_txt))

#Lista - basicamente e uma variavel que suporta muitos valores
aluno = ["Pedro J","Rhayna","Daniel","Luiz"]

print(aluno)
#se eu uso o nome da lista apenas, eu vou exibir todos os seus elementos
#primeiro elemento do computador é o 0.

print(aluno[2])
#posso entao utilizar o index da lista do elemento na lista para chama-lo

print(aluno[-1])
#o ultimo elemento é sempre -1

pessoa = {"nome":"Leandro","idade":33,"cidade":"São Caetano do Sul"}

print(pessoa)
print(pessoa["nome"])