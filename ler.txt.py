arquivo = open("loremipsum.txt", "r")

conteudo = arquivo.read()

print("Conteúdo completo do arquivo:\n")
print(conteudo)

arquivo.close()


arquivo = open("loremipsum.txt", "r")

print("\nPrimeira linha do arquivo:\n")
print(arquivo.readline())

arquivo.close()


arquivo = open("loremipsum.txt", "r")

print("\nPrimeiros 3 caracteres do arquivo:\n")
print(arquivo.read(3))

arquivo.close()


print("\nLeitura utilizando WITH:\n")

with open("loremipsum.txt", "r") as arquivo:
    conteudo_with = arquivo.read()
    print(conteudo_with)