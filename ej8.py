#EAAP
#VERIFICACION DE CONTRASEÑA
contraseña = input("Introduce una contraseña")

# Calculamos la longitud de la contrasena
longitud = len(contraseña)

# Verificamos si contiene números
contiene_numeros = any(char.isdigit() for char in contraseña)

# Verificamos si contiene mayúsculas
contiene_mayusculas = any(char.isupper() for char in contraseña)

# Evaluamos la seguridad de la contraseña
if longitud >= 12 and contiene_numeros and contiene_mayusculas:
    print("Contraseña fuerte.")
elif longitud >= 8 and (contiene_numeros or contiene_mayusculas):
    print("Contraseña moderada. Recomendado mejorar.")
else:
    print("Contrasena debil. Cambiar inmediatamente")
# Mostramos detalles
print("Longitud de la contraseña:", longitud)
print("¿Contiene números ?: ", contiene_numeros)
print("¿Contiene mayúsculas ?: ", contiene_mayusculas)