pares = 0
impares = 0
soma_pares = 0
soma_impares = 0
quantidade = 0

while True:
    numero = int(input("Digite um número inteiro (0 para parar): "))
    if numero == 0:
        break 

    quantidade += 1

    if numero % 2 == 0: 
        pares += 1
        soma_pares += numero
    else:  
        impares += 1
        soma_impares += numero

print("\n--- Resultado ---")
print(f"Quantidade total de números: {quantidade}")
print(f"Quantidade de pares: {pares}, Somatório dos pares: {soma_pares}")
print(f"Quantidade de ímpares: {impares}, Somatório dos ímpares: {soma_impares}")