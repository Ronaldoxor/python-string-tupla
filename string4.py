#Fatiamento de Strings(slicing)

#O operador [n:m] retorna a parte da string do "enésimo" acarctere ao "emésimo" caractere, incluindo o primeiro, mas excluindo o último

texto = 'exemplo de texto'

a = texto[0:7]
b = texto[8:15]
c = texto[8:10]

print(a)
print(b)
print(c)

#Se omitir o primeiro índice(antes dos dois pontos),a fatia começa no início da string.

#Se omitir o segundo índice, a fatia vai ao fim da string.

texto = 'banana'
print(texto[:3])
print(texto[3:])
print(texto[:])

#Se o primeiro índice for maior ou igual ao segundo, o resultado é uma string vazia

texto = 'banana'

print(texto[3:3])

#Podemos ter um terceiro parâmetro indicando o passo

#Ele determina o incremento entre cada índice para o fatiamento.

#string[inicio:fim:passo]

texto = "Exemplo de Texto"

print(texto[0:10:2]) #de dois em dois
print(texto[::2]) #do início ao fim de dois em dois
print(texto[::-1]) #do fim ao início