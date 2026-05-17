numeros = [45, 12, 89, 3, 27, 56, 91, 18, 72, 6, 33, 50, 14, 67, 25]

print("Array de números original:")
print(numeros)

numeros.sort()

print("\nArray de números em ordem crescente:")
print(numeros)

numeros.sort(key=None, reverse=True)

print("\nArray de números em ordem decrescente:")
print(numeros)


dados = [
    "Luis Fellipe",
    "2004-05-10",
    "123.456.789-00",
    "12.345.678-9"
]

print("\nArray de strings original:")
print(dados)

dados.sort()

print("\nArray de strings em ordem crescente:")
print(dados)

dados.sort(key=None, reverse=True)

print("\nArray de strings em ordem decrescente:")
print(dados)