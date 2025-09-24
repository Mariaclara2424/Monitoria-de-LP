
x = int(input("Digite o valor inicial (x): "))
y = int(input("Digite o valor final (y): "))

quantidade = 0
soma = 0

print("\nNúmeros do loop: ", end="")

for numero in range(x, y + 1, 2):  
    print(numero, end=" ")  
    quantidade += 1
    soma += numero

print("\n\n--- Resultado ---")
print(f"Quantidade de números: {quantidade}")
print(f"Soma dos números: {soma}")
