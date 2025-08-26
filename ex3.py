def vogais(texto):
    cont = 0
    for x in texto:
        if x.lower() == "a" or x.lower() == "e" or x.lower() == "i" or x.lower() == "o" or x.lower() == "u":
            cont += 1
    return cont

texto = input("Digite o texto: ")
print(f'A quantidade de vogais será {vogais(texto)}')