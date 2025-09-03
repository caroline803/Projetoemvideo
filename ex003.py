'''
n1 = int(input("digite um valor :"))
n2 = int(input("digite outro valor:"))
s = n1+n2
#print('A soma entre',n1,'e',n2,'=',s)
print("A soma entre {} e {} = {}".format(n1,n2,s))
'''
a = input('Escreva um valor:')
print("O tipo primitivo do valor:", type(a))
print("Valor e igual a espaços:", a.isspace())
print("Valor e numérico:", a.isnumeric())
print("Valor e ilfabético", a.isalpha())
print("Valor e alfanumérico",a.isalnum())
print("Valor esta em minúsculo",a.isupper())
print("Valor esta em maiúsculo", a.islower())
print("Valor esta  capitalizado", a.istitle())



