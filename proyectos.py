# ptivipios de retum 
 # lo que hace el retum es devolver lo que esta pasado en mi codigo de como esos numeros 


# def multiplicar (numero_uno, numero_dos):
#     #resultado = numero_uno * numero_dos
#     return numero_uno * numero_dos

# x = multiplicar(5, 5)
# print(x)

#argumentos de python

# def saludo (nombre, apelldio, lenguaje):
#      print("Mucho gusto " + nombre,  'Tu apelledio es ' + apelldio, "y Estas aprendiendo este lenguaje " + lenguaje)

# saludo (nombre = 'Jordan', apelldio= 'Jativa', lenguaje= 'python' )

# def saludo (nombre):
#      return nombre

# saludo = ("Jordan Jativa") 
# print(saludo)
    
# practica de funciones anidadas en python

# Las funciones anidadas sirven para hacer menos lineas de codigo y sea mas limpio por ejemolo lo que vamos haver abajo

#print(round(abs(float(input("Ingresa un numero  ")))))

#Ambito de una variable

# en esta parte me enseñan como se puede usar una variable en un def que sea local o global un ejemplo 

# nombre = "Jordan"

# def mostrar_nombre():
#     #nombre = "Jordan"
#     print(nombre)


# mostrar_nombre ()

#Practicas de arg

# la parte de arg me puede aydar a que el codigo pueda hacerse ,as corto y mas practico y que funcione de manera que uno pueda hacer unas tuplas y que pueda hacer unas sumas grandes como en una tipo ista

# def suma(*args):
#     suma = 0
#     cosas = list(args)
#     cosas[0] = 0
#     for i in cosas:
#         suma += i
#     return suma
#     #      0  1  2  3  4  
#         #  1  2  3  4
# print(suma(4, 2, 3, 4, 5, 6))

# practica de kuars
# los cuars no son tan importantes si no que le ** doble asterisco 

# def hola(**kwars):
#     print("hola", end=' ')
#     for clave, valor in kwars.items(): 
#         print(valor, end=' ')

# hola(Etiqaueta='Señor', nombre='Jordan', apellidos='Jativa', Lengusje_de_programacion=',estudias Python?')

# practica de format
#hasta donde vi, puedo hacer qeu un texto tenga letras con un str para remplazar algo

# str1 = "extraordinaria"
# str2 = "paradon"

#print("Otra parada {} de tibut curtua que {} de tibut curtua".format(str1, str2))
#print("Otra parada {str1} de tibut curtua que {str2} de tibut curtua".format(str1= "extraordinario", str2 = "paradon"))

#texto = "Otra parada {} de tibut curtua que {} de tibut curtua"
#print(texto.format(str1, str2))

# nombre = "Jordan"
# print("Hola, mi nombre es {}".format(nombre))

# numero = 1000
# #print("El numero de PI es {:.2f}".format(numero)) 
# print("El numero de es {:b}".format(numero)) 
# print("El numero de es {:o}".format(numero)) 
# print("El numero de es {:x}".format(numero)) 
# print("El numero de es {:e}".format(numero))

 #Proyecto persona numero 1

# nombre1 = input("Escribe tu nombre: ")
# nombre2 = input("Escribe tu nombre: ")

# amor = hash(nombre1 + nombre2) %100
# print(amor)

# esta parte la hice yo 
# while True:
#     nombre1 = input("Nombre : ")
#     nombre2 = input("Nombre : ")

#     porcentaje = hash(nombre1 + nombre2) % 101  
#     print("Compatibilidad:", porcentaje, "%")

#     if porcentaje <= 30:
#         print("mejor como amigos")
#     elif porcentaje <= 70:
#         print("puede funcionar")
#     else:
#         print("alma gemela 💘")

#     print("-" * 30)

# #0tro 
# import hashlib

# while True:
#      nombre1 = input("Nombre 1: ")
#      nombre2 = input("Nombre 2: ")

#      texto = (nombre1 + nombre2).encode()
#      numero = int(hashlib.sha256(texto).hexdigest(), 16)

#      porcentaje = numero % 101
#      print("Compatibilidad:", porcentaje, "%")

#      from PIL import Image

#      def mostrar_imagen(ruta):
#          img = Image.open(ruta)
#          img.show()

#      if porcentaje <= 30:
#          print("mejor como amigos")
#          mostrar_imagen("amigos.jpeg")
#      elif porcentaje <= 70:
#          print("puede funcionar")
#          mostrar_imagen("puede funcionar.jpeg")
#      else:
#          print("alma gemela 💕")
#          mostrar_imagen("almas jemelas.jpeg")

#falta estudiar un poco de esta parte del code de arriba

#otro proyecto

# ella = "Anahi"
# se_fue = "Porque te fuistes de mi lado :( )"
# print(ella)
# print(se_fue)
# import time

# letra = "In another life, I would be your girl We keep all our promises, be us against the world"

# for i in letra:
#     print(i, end="", flush=True)
#     time.sleep(0.2)



