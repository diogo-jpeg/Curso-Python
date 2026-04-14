"""
1. (n + n)
2. **
3. * / // %
4. + - 
"""

#Objetivo 1024
conta_1 = 1 + 1 ** 5 + 5 #7
print(conta_1)
conta_1_bool = 1 + 1 ** 5 + 5 == 1024 #7
print(conta_1_bool)

conta_2 = (1 + 1) ** (5 + 5) #1024
print(conta_2)
conta_2_bool = (1 + 1) ** (5 + 5) == 1024 #1024
print(conta_2_bool)

conta_3 = (1 + int(0.5 + 0.5)) ** (5 + 5) #1024
print(conta_3)
conta_3_bool = (1 + int(0.5 + 0.5)) ** (5 + 5) == 1024 #1024
print(conta_3_bool)