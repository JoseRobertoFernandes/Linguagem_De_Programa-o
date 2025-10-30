#Ciclo 2 - Linguagem de Programação

#Atividade 5
import string
#Função
def inverter_frase(string):
    palavras=string.split()
    inverso = [palavra[::-1] for palavra in palavras]  # inverte cada palavra
    nova_frase = ' '.join(inverso)  # junta tudo novamente com espaços
    return nova_frase
#Função principal
def main():
    frase = input("Digite a frase: ")
    invertida = inverter_frase(frase)
    print("A frase original")
    print(frase)
    print("A frase invertida")
    print(invertida)

main()

