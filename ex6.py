def remove_espaco(texto):
    frase = texto.strip()
    return frase

texto = input("Digite o texto: ")
print(f'A frase sem espaços será {remove_espaco(texto)}')