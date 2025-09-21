#Entrada de dados
print("Digite sua idade em anos, meses e dias, respectivamente, para obter a conversão para dias.")
print("Anos:")
Idade_a = (int(input()))
print("Meses:")
Idade_m = (int(input()))
print("Dias:")
Idade_d = (int(input()))
           
#Processamento
idade_a = (Idade_a * 365)
idade_m = (Idade_m * 30)
idade_t = (idade_a + idade_m + Idade_d)
           
#Saida de dados
print(f"O valor da sua idade convertida para dias é igual a {idade_t} dias")
