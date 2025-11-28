""""
f=5
5!=5*4*3*2
=>
boucle de 2=> n
"""
f=int(input("donnez un entier"))
def fact(x):
    fa=1
    for i in range(2,x+1):
        fa=fa*i
        #fa*=i
    return fa
factoriel=fact(f)
print("le factoriel de", f, "est:", factoriel)