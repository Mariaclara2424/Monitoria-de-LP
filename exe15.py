valor_hora = float(input("Digite quanto você ganha por hora: "))
horas_trabalhadas = float(input("Digite o número de horas trabalhadas no mês: "))


salario_bruto = valor_hora * horas_trabalhadas


imposto_renda = salario_bruto * 0.11  
inss = salario_bruto * 0.08           
sindicato = salario_bruto * 0.05      

salario_liquido = salario_bruto - (imposto_renda + inss + sindicato)

print("Salário bruto: R$", salario_bruto)
print("Desconto IR (11%): R$", imposto_renda)
print("Desconto INSS (8%): R$", inss)
print("Desconto Sindicato (5%): R$", sindicato)
print("Salário líquido: R$", salario_liquido)