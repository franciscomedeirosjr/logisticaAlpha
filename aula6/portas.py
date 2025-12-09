# as portas logicas sao divididas 3 para principais
# porta NOT - negar alguma informação (Não)
# porta do OR - porta para condição (ou)
# porta do AND - porta de condição (e)

# exemplos

a = True
b = False

# seja a variavel a ou b quaisquer a gente
print("Not A:", not a)
# em alguns momentos eu posso usar o operador != para falar que é diferente

# porta or
print("a ou b:", a or b)

# porta do and
print("a e b", a and b)

# ------- exemplo de como usar OR ------

idade = 16
carteira = False
# enquanto for menor de idade E nao tiver carteira o sistema pergunta
# se eu fiz aniversario e se eu tirei a carteira
# quando eu  tiver idade + carteira ele fala que eu posso dirigir
while idade < 18 or carteira == False:
    pergunta_aniversario = input("Voce ja fez aniversario")
    if pergunta_aniversario.lower() == "sim":
        idade = idade +1
        print("parabens, entao voce tem", idade)
    pergunta_carteira = input("Você tirou carta")
    if pergunta_carteira.lower() == "sim":
        carteira = True
        
print("pode dirigir")




