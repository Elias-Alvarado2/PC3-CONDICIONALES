#EAAP
#RENDIMIENTO
bonificacion=2400
inaceptable=0
aceptable=0.4
meritorio=0.6
puntos=float(input("Introduce tu puntuacion: "))
#clasificacion
if puntos==inaceptable:
    nivel="Inaceptable"
elif puntos==aceptable:
    nivel="Aceptable"
elif puntos>=meritorio:
    nivel="Meritorio"
else:
    nivel=""
if nivel=="":
    print("Puntuacion invalida")
else:
    print(f"Tu nivel de rendimiento es {nivel}")
    print("Te corresponde una bonificacion de Q", bonificacion*puntos)    