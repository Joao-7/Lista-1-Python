salario= float(input("Salário inicial: "))
tempserv = float(input("Tempo de serviço: "))

if tempserv < 2:
    aumento = salario * 0.05
elif tempserv < 5:
    aumento = salario * 0.10
else:
    aumento = salario * 0.15

print("Salário com aumento:", salario + aumento)