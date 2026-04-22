#EAAP
#Asignacion de proyectos

años=int(input("Cuantos años tiene de experiencia"))
preferencia=input("Que tipo de tecnologia prefiere trabajar (backend, frontend, fullstack)")
#Evaluamos la experiencia

if años>=5:
    senior=True
else:
    senior=False
if preferencia=="backend" and senior:
    print("Proyecto: banco digital")
elif preferencia=="frontend" and senior:
    print("Proyecto asignado: Plataforma de ventas")
elif preferencia=="fullstack" and senior:
    print("Proyecto: Sistema ERP completo")
elif preferencia == "frontend" and not senior:
    print("Proyecto asignado: Diseno de landing pages.")
elif preferencia == "fullstack" and not senior:
    print("Proyecto asignado: Módulo de autenticación de usuarios.")
else:
    print("Error: Tecnologia ingresada no reconocida.")