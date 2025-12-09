# vamos tentar descobrir ips de sites
# socket - comunicacao entre maquinas

import socket 
site = input("Digite o nome do site - ex:google.com")
try:
    ip = socket.gethostbyname(site)
    # tudo na internet tem um hostname
    print(ip)
except socket.gaierror:
# se nao funcionar ele me diz o erro
    print("deu erro")