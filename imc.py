taille=float(input("donnez votre taille en metre: "))
poids=float(input("donnez votre poids en kg: "))
imc=round(poids/(taille*taille))
# imc=poids/(taille**2) => ** est l'operateur d'exponentiation
print("imc=", imc)
if imc<18.5:
    print("vous etes en insuffisance ponderale")
elif imc<= 25:
    print("vous avez un poids normal")
else:
    print("vous etes en surpoids")