#Funções de string

#Python tem um conjunto de funções que podem ser utilizada para manipular strings



#upper()

#Retorna a string em letras maiúsculas

a = "Hello World"
print(a.upper())

#lower()

#Retorna a string em letras minúsculas

a = "Hello World"
print(a.lower())

#strip()

#Remove qualquer espaço em branco do início ou do fim
a = " Hello, World! "
print(a.strip())

#count()

#Conta quantas ocorrências de uma substring existem em uma string

txt = "I love apples, apple are my favorite fruit"
x = txt.count("apple")
print(x)

#replace()

#Substitui uma substring por outra substring

a = "Hello, World!"
print(a.replace("o","J"))

#split()

#Divide a string em substrings de acordo com um separador, e retorna uma lista com a string dividida.

a = "banana,abacaxi,maçã!"
print(a.split(","))

#Concatenação

#Para concatenar(juntar) duas ou mais strings, podemos usar o operador +

a = "Hello"
b = "World"
c = a + " " + b
print(c)