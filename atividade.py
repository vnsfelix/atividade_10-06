print("--- Etapa 1: Valores Fixos ---")

salario_fixo = 3000.00
taxa_imposto = 0.15

valor_imposto = salario_fixo * taxa_imposto
salario_final = salario_fixo - valor_imposto

print(f"Salário Bruto: R$ {salario_fixo:.2f}")
print(f"Taxa de Imposto: {taxa_imposto * 100:.1f}%")
print(f"Valor do Imposto Descontado: R$ {valor_imposto:.2f}")
print(f"Salário Líquido Final: R$ {salario_final:.2f}")
print("-" * 30)


# ==========================================
# ETAPA 2: Entrada de Dados do Usuário
# ==========================================

print("\n--- Etapa 2: Entrada do Usuário ---")

salario_usuario = float(input("Digite o seu salário bruto (Ex: 2500.50): "))
taxa_imposto = float(
    input("Digite a taxa de imposto em porcentagem (Ex: 10 para 10%): ")
)
taxa_calculo = taxa_imposto / 100

valor_imposto = salario_usuario * taxa_calculo
salario_final = salario_usuario - valor_imposto


print("\n--- Resultados Finais ---")
print(f"Salário Bruto: R$ {salario_usuario:.2f}")
print(f"Imposto ({taxa_imposto}%): R$ {valor_imposto:.2f}")
print(f"Salário Líquido a Receber: R$ {salario_final:.2f}")