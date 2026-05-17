arquivo = open("texto.txt", "w")

texto = list()

texto.append("Python é uma linguagem muito utilizada.\n")
texto.append("Estou aprendendo persistência de dados com Python.\n")
texto.append("Manipular arquivos em Python é simples e eficiente.\n")
texto.append("Esta atividade demonstra escrita de dados em arquivos.\n")

arquivo.writelines(texto)

arquivo.close()

print("Arquivo texto.txt criado com sucesso!")