#Comentário em uma linha

"""

COmentário
em mais de
uma linha

"""
print(123) #Exibe 123
print('123') #Exibe 123
print(1+1) #Exibe 123

#print(Argumento1, Argumento2, ...)
print(12, 34) #Exibe 12 34
print(12, 1+1) #Exibe 12 2

#sep="Separador", Funciona com "" e ''
print(52, 78, 10, sep="-") #Exibe 52-78-10
print(52, 78, 10, sep=':') #Exibe 52:78:10

#end="Final do Print", Funciona com "" e ''
print(52, 78, 10, sep="-", end="\n\n") #Exibe 52-78-10 e termina quebrando a linha duas vezes
print(52, 78, 10, sep=':', end='*') #Exibe 52:78:10 não quebra a linha no final somente coloca um *