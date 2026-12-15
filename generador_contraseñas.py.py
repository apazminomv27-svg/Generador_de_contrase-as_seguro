import secrets
import string

print("===================================")
print("   GENERADOR DE CONTRASEÑAS SEGURAS" )
print("===================================")

while True:
    try:
        longitud = int(input("¿Cuantos caracteres tendra la conttraseña? (8-128): "))

        if longitud < 8 or longitud > 128:

            print("Error: elige una longitud entre 8 y 128. ")
            continue

        minusculas = input("¿Inluir letras minusculas? (s/n): ").lower()
        mayusculas = input("¿Incluir letras mayusculas?(s/n): ").lower()
        numeros = input("¿Inluir numeros?(s/n): ").lower()
        simbolos = input("¿Inluir simbolos?(s/n): ").lower()

        caracteres = ""

        if minusculas == "s":
            caracteres += string.ascii_lowercase

        if mayusculas == "s":
            caracteres += string.ascii_uppercase

        if numeros == "s":
            caracteres += string.digits
 
        if simbolos == "s":
            caracteres += string.punctuation

        if caracteres == "":
            print("Error: debes elegir al menos un tipo de caracter.")
            continue

        contraseña = " ".join(secrets.choice(caracteres) for _ in range (longitud))

        print("\nTu contraseña generada es: ")
        print(contraseña) 

        repetir = input("\n¿Deseas generar otra contraseña?(s/n):").lower()

        if repetir != "s":
            print("¡Gracias por usar el generador!")
            break

    except ValueError:
        print("Error: debes ingresar un numero valido.")



        


