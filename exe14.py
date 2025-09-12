peso = float(input("Digite o peso de peixes (em kg): "))

excesso = 0
multa = 0

if peso > 50:
    excesso = peso - 50
    multa = excesso * 4


print("Peso total de peixes:", peso, "kg")
print("Excesso de peso:", excesso, "kg")
print("Valor da multa: R$", multa)