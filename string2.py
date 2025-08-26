#Percorrendo uma String

#Como as strings são listas, podemos percorrer os caracteres em uma tsring com um loop for

for x in "banana":
    print(x)

#Tamanho da string

#Para obter o tamanho de uma string, usamos len()

a = "Hello, World"
print(len(a))

#Busca em string

#Para verificar se uma determinada frase ou caractere está presente em uma string, podemos usar a palavra chave in

#Verifica se "free" está presente na string
txt = "The best things in life are free"
print("free" in txt)

#Usando em um if
txt = "The best things in life are free!"
if "free" in txt:
    print("Free esta presente no texto")

#Para verificar se uma determinada frase ou caractere não está presente em uma string, podemos usar as palavras-chave not in

#Verifique se "expensive" está presente na string
txt = "The best things in life are free!"
print("expensive" not in txt)

#Usando em um if
txt = "The best things in life are free!"
if "expensive" not in txt:
    print("expensive nao esta presente no texto")