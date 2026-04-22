#EAAP
#DIAGNOSTICO COMPU
encendido = input("¿La computadora enciende? (si/no): ")

# Solicitamos si escucha algún pitido 
pitido = input("¿Escuchas algún pitido al encender? (si/no) : ")

# el monitor muestra imagen
imagen = input("¿El monitor muestra imagen? (si/no): ")

# evaluamos si no enciende
if encendido == "no":
    print ("Diagnostico: Verificar conexion")
# Si enciende
else:
# Evaluamos si hay pitidos
    if pitido == "si":
        print("Diagnóstico: Problema de hardware")
    else:
# Evaluamos si hay imagen
        if imagen == "no":
         print("Diagnóstico: Revisar conexión del monitor o tarjeta de video.")
        else:
          print("Diagnóstico: La computadora parece encender correctamente.")