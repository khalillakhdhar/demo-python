#a / b => b#0
a=0
b=0
a=int(input("Entrez le dividende (a): "))
while b==0:
    b=int(input("Entrez le diviseur (b) different de 0: "))
res=a / b
print(f"Le resultat de la division de {a} par {b} est: {res}")
