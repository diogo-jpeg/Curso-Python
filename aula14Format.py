a = 'AAAAAA'
b = 'B'
c = 1.1
#Sem número não aparecer segue a ordem do format
string = 'a={} b={} c={:.2f}'
formato = string.format(a, b, c)

string_2 = 'a={0} a={0} b={1} a={0} c={valor3:.2f}'
formato_2 = string_2.format(a, b, valor3=c)

print(formato)
print(formato_2)