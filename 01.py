#Entrada de dados
print("Por favor, digite dois valores.")
print("Insira o primeiro valor:")
Valor_1 = float(input())
print("Insira o segundo valor:")
Valor_2 = float(input())
Valor1_str = str(Valor_1)
Valor2_str = str(int(Valor_2))

#Processamento
soma = (Valor_1 + Valor_2)
concatenacao = (Valor1_str + Valor2_str)
multiplicacao = (Valor_1 * Valor_2)
multi_str = (Valor1_str * int(Valor_2))
divisao = (Valor_1 / Valor_2)
divisao_int = (Valor_1 // Valor_2)
potencia = (Valor_1 ** Valor_2)
resto = (Valor_1 % Valor_2)

#Saida de dados
print(f"A soma dos valores é igual a {soma}")
print(f"A concatenação das strings é igual a {concatenacao}")
print(f"A multiplicação dos valores é igual a {multiplicacao}")
print(f"A multiplicação das strings é igual a {multi_str}")
print(f"A divisão dos valores é igual a {divisao}")
print(f"A divisão inteira dos valores é igual a {divisao_int}")
print(f"O resultado da potência, do valor 1 sobre o valor 2, é igual a {potencia}")
print(f"O resto da divisão inteira entre o valor 1 e o valor 2 é igual a {resto}")
