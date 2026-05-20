mes = int(input("Digite o número do mês (1-12): "))

if mes == 1:
    print("Janeiro")
elif mes == 2:
    print("Fevereiro")
elif mes == 3:
    print("Março")
elif mes == 4:
    print("Abril")
elif mes == 5:
    print("Maio")
elif mes == 6:
    print("Junho")
elif mes == 7:
    print("Julho")
elif mes == 8:
    print("Agosto")
elif mes == 9:
    print("Setembro")
elif mes == 10:
    print("Outubro")
elif mes == 11:
    print("Novembro")
elif mes == 12:
    print("Dezembro")
else:
    print("Mês do ano inválido!")
    
    
# Usando lista:

# meses = ["Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho",
#          "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"]

# mes = int(input("Digite o número do mês (1-12): "))

# if 1 <= mes <= 12:
#     print(meses[mes - 1])
# else:
#     print("Mês do ano inválido!")