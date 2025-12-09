from funcoes import *

while True:
    menu()
    opcao = int(input("escolha uma opção"))
    
    if opcao == 1:
        menu_objetivo()
        objetivo = int(input("Qual seu objetivo?"))
        peso = float(input("qual seu peso(kg)"))
        
        resultado_proteinas = calc_proteinas(peso, objetivo)
        print("Você precisa de", round(resultado_proteinas,2))
        # o comando round arredonda um numero
        #ex 3,1415- round(numero,2) = 3,14
    elif opcao == 2:
        peso = float(input("Qual seu peso (kg)"))
        altura = float(input("Qaul sua altura em metros"))
        
        resultado_imc = calc_imc(peso, altura)
        print("Seu IMC é de", resultado_imc)
    else:
        print("Tchau")
        break