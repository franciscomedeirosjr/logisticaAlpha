#if é o comando "=SE" do excel
#ou seja ele é o comando de condições 

idade = int(input("Qual sua idade?"))

if idade >= 18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")
    
    
#utilizando elif
#estudo de caso "prova de soft skills"
#NOTA A - 9 OU 10
#NOTA B - 7 OU 8
#NOTA C - 5 OU 6
#NOTA D - 4 OU MENOR

nota1 = int(input("Qual a nota 1?"))
nota2 = int(input("Qual a nota 2?"))
nota3 = int(input("Qual a nota 3?"))

media =(nota1+nota2+nota3)/3

if media > 10:
    print("Erro ao informar as notas")
elif media >= 9:
    print("Nota A")
elif media >= 7:
    print("Nota B")
elif media >= 5:
    print("Nota C")
else:
    print("Nota D")