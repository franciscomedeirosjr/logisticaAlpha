#quais são os operadores matematicos da informatica ?
#soma +
#subratação -
#multiplicação *
#divisão /
# para mostrar o resto da divisão %

#criar o jogo do par ou impar usando if
#REGRAS 
#PERGUNTAR AO USUARIO DOIS NUMEROS
#SOMAR ESSES DOIS NUMEROS
#SE O RESTO FOR 0 É PAR
#SE NÃO É IMPAR

numero1 = int(input("Informe um numero?"))
numero2 = int(input("Informe um numero?"))

parouimpar = (numero1+numero2)

if parouimpar % 2 == 0:
    print("Par")
else:
    print("Impar")

