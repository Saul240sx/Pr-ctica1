#Saúl Canales Méndez
#Práctica 1

#Ejercicio1
numero = int(input("Ingresa un número: "))
if numero % 2 == 0:
    print("Par")
else:
    print("Impar")

#Ejercicio2
numero = int(input("Ingresa un número: "))
if numero > 0:
    print("Positivo")
elif numero < 0:
    print("Negativo")
else:
    print("Cero")

#Ejercicio3
edad = int(input("Ingresa tu edad: "))
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

#Ejercicio4
calificacion = int(input("Ingresa tu calificación: "))
if calificacion >= 60:
    print("Aprobado")
else:
    print("Reprobado")

#Ejercicio5
calificacion = int(input("Ingresa tu calificación: "))
if calificacion >= 90:
    print("A")
elif calificacion >= 80:
    print("B")
elif calificacion >= 70:
    print("C")
elif calificacion >= 60:
    print("D")
else:
    print("F")

#Ejercico 6
temperatura = float(input("Ingresa la temperatura en °C: "))
if temperatura < 0:
    print("Sólido")
elif temperatura <= 100:
    print("Líquido")
else:
    print("Vapor")
