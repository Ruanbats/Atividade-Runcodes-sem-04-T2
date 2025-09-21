#Entrada de dados
print("Digite uma temperatura em graus Celsius, para obter a conversão para fahrenheit")
print("Temperatura em graus Celsius:")
temperatura_c = (float(input().strip("°C")))

#Processamento
fahrenheit = (temperatura_c *(9/5)) + 32

#Saida de dados
print(f"{temperatura_c}°C equivale a {fahrenheit}°F em fahrenheit")
