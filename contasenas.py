import random
import string

# Pedir longitud
longitud88= int(input("Ingrese la longitud de la contraseña (mínimo 8): "))

if longitud < 8:
    print("Error: la contraseña debe tener mínimo 8 caracteres")
else:
    caracteres = string.ascii_letters + string.digits + "!@#$%"
    contraseña = ""

    for i in range(longitud):
        contraseña += random.choice(caracteres)

    print("Su contraseña segura es:", contraseña)