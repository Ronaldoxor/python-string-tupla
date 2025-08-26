def contagem_palavras(texto):
    lista = texto.split(" ")
    cont = len(lista)
    return cont

texto = input(f'Digite o texto: ')
print(f'A quantidade de palavras é igual a {contagem_palavras(texto)}')