import math

area = float(input("Digite o tamanho da área a ser pintada (m²): "))

area = area * 1.1

litros_necessarios = area / 6


latas_18 = math.ceil(litros_necessarios / 18)
preco_latas_18 = latas_18 * 80

galoes_36 = math.ceil(litros_necessarios / 3.6)
preco_galoes_36 = galoes_36 * 25

latas_mistura = int(litros_necessarios / 18)
resto_litros = litros_necessarios - (latas_mistura * 18)
galoes_mistura = math.ceil(resto_litros / 3.6)
preco_mistura = (latas_mistura * 80) + (galoes_mistura * 25)


print("\nOpção 1: Apenas latas de 18 litros")
print("Quantidade de latas:", latas_18)
print("Preço total: R$", preco_latas_18)

print("\nOpção 2: Apenas galões de 3,6 litros")
print("Quantidade de galões:", galoes_36)
print("Preço total: R$", preco_galoes_36)

print("\nOpção 3: Mistura de latas e galões")
print("Quantidade de latas:", latas_mistura)
print("Quantidade de galões:", galoes_mistura)
print("Preço total: R$", preco_mistura)