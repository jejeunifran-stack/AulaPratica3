def calcular_media(notas):
    soma = 0
    for n in notas:
        soma += n
    return soma / len(notas)

print(calcular_media([10, 8, 9]))

