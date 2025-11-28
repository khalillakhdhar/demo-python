a=int(input("Entrez le premier nombre: "))
b=int(input("Entrez le deuxieme nombre: "))
""""
pgcd(a,b)
a=25, b=15
a=a-b=10 => b=15
b=b-a=5  => a=10
a=a-b=5  => b=5
a=a-b=0  => b=5
pgcd=5

"""
def pgcd(x, y):
    while(x!=y):
        if(x>y):
            x=x-y
        else:
            y=y-x
    return x
result=pgcd(a,b)
print("Le pgcd de", a, "et", b, "est:", result)

