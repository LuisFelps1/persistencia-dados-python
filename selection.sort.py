array = [45, 12, 89, 3, 27, 56, 91, 18, 72, 6, 33, 50, 14, 67, 25]

print("Array original:")
print(array)

for i in range(len(array)):

    menor = i

    for j in range(i + 1, len(array)):

        if array[menor] > array[j]:
            menor = j

    array[i], array[menor] = array[menor], array[i]

print("\nArray ordenado em ordem crescente:")
print(array)