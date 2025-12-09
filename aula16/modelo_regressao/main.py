# importar as bibliotecas para o sistema
# biblioteca de inteligencia artificial
from sklearn.linear_model import LinearRegression
# a inteligencia artificial em geral nao trabalha sozinha
# ela depende de ferramentas para tratar os dados
import pandas as pd
# pandas para ler os dados
import matplotlib.pyplot as plt
# para mostrar os dados

# entrada de dados - ler os dados
# processamento de dados - interpretar eles
# saída de dados - exibição de informações

# 1 - LER
df_dados = pd.read_csv("aula16\modelo_regressao\dados.csv")
print(df_dados)
print(df_dados.head()) # exibi 5 linhas

# 2 - PROCESSAR OS DADOS
# var independente
x_independente = df_dados[["horas_estudo"]]
# var dependente
y_dependente = df_dados[["nota"]]

# 2 - criar um modelo de regressao linear
modelo = LinearRegression()

# 2 - treinar o modelo
modelo.fit(x_independente, y_dependente)

# 2 - exibir os dados
print("coeficiente", modelo.coef_[0]) # inclinação
print("interceptação", modelo.intercept_)
# onde os pontos se encontram

# 3 - SAÍDA DOS DADOS
# 3 - o que eu quero prever?
nova_hora = [[9]] # anota o que quer prever

# vou prever
prever = modelo.predict(nova_hora)
# mostrar a previsão
print("se você estudar", nova_hora, "sua nota vai ser de", prever)

# SEMPRE A REGRESSAO LINEAR OU SEJA A PREVISAO DEVE TER DOIS GRAFICOS EM UM
# SENDO ELES O GRAFICO DE DISPERSAO COM O GRAFICO DE LINHA
plt.plot(df_dados["horas_estudo"],modelo.predict(x_independente))
plt.scatter(df_dados["horas_estudo"], df_dados["nota"])

plt.show()