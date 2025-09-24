quantidade = int(input("Digite a quantidade de alunos na sala: "))

contador = 0
soma_notas = 0

while contador < quantidade:
    nota = float(input(f"Digite a nota do aluno {contador+1}: "))
    soma_notas += nota
    contador += 1

media = soma_notas / quantidade

print(f"\nQuantidade de alunos: {quantidade}")
print(f"Soma das notas: {soma_notas}")
print(f"Média da turma: {media:.2f}")
