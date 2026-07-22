# Pares e impares
def contar_pares_impares(numeros):
    pares = 0
    impares = 0
    for num in numeros:
     if num % 2 == 0:
         pares += 1
    else:
        impares += 1
    return pares, impares

numeros = []
for i in range(10):
    num = int(input("Numero {}: ".format(i+1)))
    numeros.append(num)

P, i = contar_pares_impares(numeros)
print("Pares: ", P)
print("Impares: ", i)