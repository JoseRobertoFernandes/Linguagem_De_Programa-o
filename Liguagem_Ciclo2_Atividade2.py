#Ciclo 2 - Linguagem de Programação

#Atividade 2
import math
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))

lado_maior = max(a, b, c)
if (lado_maior>a+b+c-lado_maior):
    print("Não forma um triangulo")

else:
    semi_perimetro = (a+b+c)/2
    area = math.sqrt(semi_perimetro*(semi_perimetro-a)*(semi_perimetro-b)*(semi_perimetro-c))
    print("area", area)