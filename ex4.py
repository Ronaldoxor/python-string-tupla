def lista_palavras(texto):
    lista = texto.split(" ")
    return lista

texto = input(f'Digite o texto: ')
print(f'A lista de palavras é: {lista_palavras(texto)}')