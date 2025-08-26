#Tuplas

#Tuplas são estruturas de dados básicas de Python
#Armazenam um conjunto de dados organizados sequencialmente

tupla = (4,7,8)
print(tupla)

#Diferenças entre listas e tuplas:
#1. Mutabilidade: listas são mutáveis e tuplas não
#2. Colchetes:Listas utilizam colchetes, tuplas utilizam parênteses ou apenas separação por vírgulas
#3. Desempenho: Listas consomem mais memória e são ligeiramente mais lentas em operações com manipulação de dados pois são mutáveis
#4. Uso: Listas são utilizadas para dados que podem mudar durante a execução do programa, tuplas são utilizadas para armazenar dados que não podem ser alterados.

#Tupla

#Sequências de itens
#Delimitada por parênteses
#Imutável e heterogênea

#Tupla Vazia: Não contém nenhum elemento
Tupla = ()
print(Tupla)

#Tupla com 1 elemento
#Apresenta uma virgula no final

tupla = (10,)
print(tupla)

tupla = (10)
print(tupla)

#Índice

#define a posição de um item na tupla
#índice inicial sempre é 0(zero)
#índices negativos indicam posições referentes ao final da tupla

tupla = (4,6,7,8)
print(tupla[0])
print(tupla[-1])

#Percorrendo Tuplas

#Repetição for pode ser utilizada para percorrer os itens da tupla

tupla = (4,6,7,8)
for item in tupla:
    print(item)

#Concatenação de Tuplas

#junção de duas ou mais tuplas

tupla1 = (4,7,8,3)
tupla2 = (3,4)
tupla3 = tupla1 + tupla2
print(tupla3)

#Fatiamento de tuplas

#As tuplas podem ser fatiadas, da mesma forma que as listas.

#tupla[inicio:fim:passo]

tupla = (3,10,7,88,1,95,2,5,6)

print(tupla[2:8])
print(tupla[2:8:2])
print(tupla[:]) #do início ao fim
print(tupla[::2]) #do início ao fim de 2 em 2
print(tupla[::-1]) # do fim ao início