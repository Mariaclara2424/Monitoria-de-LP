# Exercício 7: Pré-Análise de Crédito Bancário
# Complete usando and, or e not

print("--- Análise de Crédito Simplificada ---")

renda = float(input("Qual a sua renda mensal? (digite apenas números): "))
idade = int(input("Qual a sua idade? "))
negativado = input("Você possui nome negativado? (sim/nao): ").lower()

# --- Expressões lógicas ---
nome_negativado = negativado == "sim"   # True se estiver negativado
tem_renda_suficiente = renda >= 2000    # True se renda for pelo menos 2000

# Condições extras: maior de 21 OU não ter nome negativado
atende_condicao_extra = (idade > 21) or (not nome_negativado)

# Regras finais: ter renda suficiente E atender uma das condições extras
apto_para_emprestimo = tem_renda_suficiente and atende_condicao_extra

print("\nApto para próxima fase do empréstimo?")
if apto_para_emprestimo:
    print("Sim!")
else:
    print("Não.")
