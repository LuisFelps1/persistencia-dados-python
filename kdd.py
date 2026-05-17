import time

def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0, len(array) - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp


def selectionSort(array):
    for i in range(len(array)):
        menor = i

        for j in range(i + 1, len(array)):
            if array[menor] > array[j]:
                menor = j

        array[i], array[menor] = array[menor], array[i]


palavras = list()

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        palavras_linha = linha.split()

        for palavra in palavras_linha:
            palavras.append(palavra)


print("Quantidade de palavras encontradas:", len(palavras))


palavras_bubble = palavras.copy()

inicio = time.time()
bubbleSort(palavras_bubble)
fim = time.time()

print("\nOrdenação com Bubble Sort:")
print(palavras_bubble)
print("Tempo de execução:", fim - inicio, "segundos")


palavras_selection = palavras.copy()

inicio = time.time()
selectionSort(palavras_selection)
fim = time.time()

print("\nOrdenação com Selection Sort:")
print(palavras_selection)
print("Tempo de execução:", fim - inicio, "segundos")


palavras_sort = palavras.copy()

inicio = time.time()
palavras_sort.sort()
fim = time.time()

print("\nOrdenação com método nativo sort():")
print(palavras_sort)
print("Tempo de execução:", fim - inicio, "segundos")


with open("palavras_ordenadas.txt", "w", encoding="utf-8") as arquivo:
    for palavra in palavras_sort:
        arquivo.write(palavra + "\n")

print("\nArquivo palavras_ordenadas.txt criado com sucesso!")