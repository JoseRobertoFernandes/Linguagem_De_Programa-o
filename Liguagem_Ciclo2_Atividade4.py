#Ciclo 2 - Linguagem de Programação

#Atividade 4
import math
#Função
def Teste_Numero_Primo(numero):
    if (numero<2):
        return False
    else:
        raiz = math.sqrt(numero)
        for i in range(2, int(raiz+1)):
            if (numero % i == 0):
                return False
        return True

#Função principal
def main():
    numero = int(input("Digite o numero: "))
    if (numero >100):
        print("O numero é invalido")
    else:
        Primo=Teste_Numero_Primo(numero)
        if (Primo):
            print(numero,"É Primo")
        else:
            print(numero, "Não é Primo")

main()

