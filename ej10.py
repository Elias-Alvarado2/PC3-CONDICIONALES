#EAAP
#BONOS DE FIN DE ANO
nombre = input("Introduce tu nombre: ")
# Solicitamos la cantidad de proyectos completados
proyectos = int(input("¿Cuantos proyectos completaste"))
# Solicitamos la cantidad de cursos completados
cursos = int(input("¿Cuantos cursos de formación completaste este ano? "))
# Solicitamos si recibió un reconocimiento oficial  
reconocimiento = input("¿Recibiste un reconocimiento oficial? (si/no): "). lower()

# Evaluamos si cumple con los requisitos del bono máximo
if proyectos >= 5 and cursos >= 3 and reconocimiento == "si":
    print (nombre, ", ¡Felicidades! Eres elegible para el bono maximo.")
# Evaluamos si cumple para un bono estándar
elif proyectos >= 3 and cursos >= 2:
    print(nombre, ", Eres elegible para un bono estándar.")
# Evaluamos si al menos completó un proyecto
elif proyectos >= 1:
    print(nombre, ", Recibirás un bono de participación.")
# Si no cumple con ninguno
else:
    print(nombre, ", No calificas para bono este año. ¡Ánimo para la próxima!")
