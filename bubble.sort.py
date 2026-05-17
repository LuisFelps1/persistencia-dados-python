def bubbleSort(array):

    for i in range(len(array)):

        for j in range(0, len(array) - i - 1):

            if array[j] > array[j + 1]:

                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

numeros = [45, 12, 89, 3, 27, 56, 91, 18, 72, 6, 33, 50, 14, 67, 25]

print("Array original:")
print(numeros)

bubbleSort(numeros)

print("\nArray ordenado em ordem crescente:")
print(numeros)