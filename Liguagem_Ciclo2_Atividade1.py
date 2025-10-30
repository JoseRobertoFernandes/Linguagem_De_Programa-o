#Ciclo 2 - Linguagem de Programação

#Atividade 1
idade_dias = int(input("Digite o valor da: "))
anos = idade_dias//365
resto = idade_dias%365
meses = resto//30
dias = resto%30
print ("Idade em dias =", idade_dias)
print ("Corresponde a:")
print("Anos:", anos)
print("Meses:", meses)
print("Dias:", dias)
