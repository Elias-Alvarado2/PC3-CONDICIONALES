#EAAP
#IMPUESTOS
edad=int(input("Introduce tu edad: "))
ingreso=float(input("Introduce tu ingreso mensual: "))
if edad >16 and ingreso >=1000:
    print("Debes tributar")
else:
    print("No debes tributar")