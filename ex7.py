lista_numeros = []
for x in range(10):
    numero = int(input("Digite um número: "))
print(f'O maior número da lista é: {max(lista_numeros)}')
print(f'O menor número da lista é: {min(lista_numeros)}')
print(f'A média dos números da lista é: {sum(lista_numeros)/len(lista_numeros)}')