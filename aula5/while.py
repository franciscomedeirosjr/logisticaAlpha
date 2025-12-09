#while comando de repitir, while == enquanto

idade = 17

while idade < 18:
    print("Você é menor de idade")
    
    #tatica do incremento
    idade = idade + 1
    
pergunta = input("digite Sim para sair")
#o simbolo != quer dizer diferente ou negar
while pergunta != "Sim":
    pergunta = input("Você digitou errado, digite mais uma vez")
    break
#comando break faz o sistema parar também

#converter tudo para minusculo

palavra = input("digite uma palavra tudo em maiusculo")

print(palavra.lower())
#. serve pra atribuir
#o comandou lower() deixa todo o comando da variavel minusculo

palavra2 = input("para finalizar o sistema digite sair ou finalizar")

while palavra2.lower() == "sair" or palavra2.lower() == "finalizar":
    print("sistema finalizado")
    
print ("Voce digitou errado, mas acabou o exemplo")
    