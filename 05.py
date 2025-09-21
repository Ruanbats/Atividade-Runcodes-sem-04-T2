#Entrada de dados
print("Digite três notas de um aluno, respectivamente, para obter o resultado da média final dele.")
print("Nota um:")
nota_1 = (float(input()))
print("Nota dois:")
nota_2 = (float(input()))
print("Nota três:")
nota_3 = (float(input()))
           
#Processamento
media_p = ((nota_1 * 2) + (nota_2 * 3) + (nota_3 * 5)) / 10
           
#Saida de dados
print(f"A média final deste aluno é igual a {media_p}")
