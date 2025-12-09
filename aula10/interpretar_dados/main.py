import pandas as pd
# import é para chamar a  biblioteca para o sistema
# o nome da biblioteca
# as blábláblá - para apelidar a biblioteca

# df quer dizer data frame (pedaço dos dados)
df_alunos = pd.read_csv("aula10/interpretar_dados/alunos.csv", sep=",", encoding="utf-8")
# caso o separador não é "," - você arruma com o argumento sep=""
# caso ele nao reconheça osoperadores digitados, alteramos com o arg encoding=""
#pd.read_csv - faz com que o pandas leia o arquivo csv para o python
print(df_alunos)

# add novo valor no data frame
# em geral o data frame tem muitos campos
# se o python le o df como chave-valor - posso utulizar o dicionario para add valores

novo_aluno = {
    "Carimbo de data/hora":"17/11/2025 10:33:42",
    "nome":"luiz",
    "cidade":"Iguape",
    "zona":"centro"
}

#add o dado
df_alunos = pd.concat([df_alunos,pd.DataFrame([novo_aluno])], ignore_index=True)
# para adicionar um novo valor, devo chamar o dataframe e atribuir a ele
# a função concat da biblioteca (pd.concat) e chamar os atributos
# cabeçalho

# salvar a info
df_alunos.to_csv("alunos.csv", index=False)

