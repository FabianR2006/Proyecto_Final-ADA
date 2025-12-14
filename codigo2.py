# Complejidad O(n)
def suma_lista(numeros):
    total = 0
    for n in numeros:
        total += n
    return total

lista = list(range(1000))
print(suma_lista(lista))

#python usar_modelo.py codigo2.py