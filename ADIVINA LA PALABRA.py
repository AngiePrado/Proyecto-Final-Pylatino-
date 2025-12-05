import turtle
import random

# TAMAÑO DE LA PANTALLA CUADRADO
ANCHO = 600
ALTO = 600

#PANTALLA DE JUEGO vta (ventana)
vta = turtle.Screen()
vta.setup(width=ANCHO+20, height=ALTO+20)
vta.title("Salva a Karel adivinando la palabra D:")
vta.bgcolor("skyblue")

#LAPIZ
karel=turtle.Turtle()  #Lapiz visible
karel.speed(3)
karel.hideturtle()    #Lapiz invisible

#PALABRA
adivinar=turtle.Turtle()
adivinar.penup()
adivinar.hideturtle()
adivinar.goto(0,-200)

# FUNCION PARA CREAR A KAREL
def  dibujar_rectangulo(t, x, y, ancho, alto, color_relleno, color_borde="black"):
    t.penup()
    t.goto(x, y)
    t.shape("square")
    # Ajuste de tamaño
    t.shapesize(stretch_wid=alto / 20, stretch_len=ancho / 20, outline=2)
    t.color(color_borde, color_relleno)
    t.stamp()
    t.shape("classic")
    t.setheading(0)

#CREAMOS A KAREL
ancho_cuerpo = 80
alto_cuerpo = 110

# A. CUERPO
def dibujar_cuerpo():
    dibujar_rectangulo(karel, 0, 0, ancho_cuerpo, alto_cuerpo, "white")  
# B. PANTALLA
def dibujar_pantalla():
    dibujar_rectangulo(karel, -3, 10, 45, 60, "white")
# C. PATA AL LADO
def pata_lado():
    dibujar_rectangulo(karel, -47, -26, 13, 13, "black")
    dibujar_rectangulo(karel, -58, -35, 12, 30, "black")
# D. PATA INFERIOR
def pata_inferior():
    dibujar_rectangulo(karel, 5, -61, 13, 13,"black")
    dibujar_rectangulo(karel, 14, -74, 30, 12, "black")
def dibujar_bolsillo ():
    dibujar_rectangulo(karel, 9, -30, 30, 5, "black") # E. BOLSILLITO

partes_cuerpo = [dibujar_cuerpo,dibujar_pantalla,dibujar_bolsillo, pata_lado, pata_inferior]

#CREAMOS LA SOGA
def dibujo_soga():
    dibujar_rectangulo (karel, -120, -81, 50,5,"black" ) #BASE
    dibujar_rectangulo(karel, -119, 16, 2,200, "black" )  #VERTICAL
    dibujar_rectangulo(karel, -75, 100, 145,1, "black" ) #HORIZONTAL
    dibujar_rectangulo(karel, -4, 82, 1,47, "black"   ) #VERTICAL

"-------JUEGO PARA ADIVINAR LA PALABRA -----------"""
def actualizar_juego (palabra, letras_adivinar):
    adivinar.clear()
    mostrar_texto = ""
    for letra in palabra:
        if letra in letras_adivinar:
            mostrar_texto += letra + " "
        else:
            mostrar_texto +="_ "
    adivinar.write(mostrar_texto, align="center", font=("Courier",24,"bold"))
    return "_" not in mostrar_texto

def juego():
    karel.clear()
    adivinar.clear()
    dibujo_soga()
    palabras = ["PYLATINO", "STANFORD", "KAREL", "VARIABLE", "CODIGO", "PYTHON", "KELLY","SANTIAGO", "CHRIS", "FELIPE", "COLOMBIA", "AMARILLO","MANDARINA","ANDES","PROYECTO","AHORCADO","SNOOPY","FLORES","SAKURA"]
    palabra_secreta = random.choice(palabras)
    letras_adivinadas = []
    errores = 0
    max_errores = 5
    ganaste = False

    actualizar_juego(palabra_secreta, letras_adivinadas)

    #BUCLE DEL JUEGO
    while errores < max_errores and not ganaste:
        intentos_totales = max_errores - errores
        intento = vta.textinput("Adivina", f"Ingresa una letra, tienes {intentos_totales} intentos: ")
        if intento:
            letra= intento.upper()
            if len(letra) ==1 and letra.isalpha():
                if letra in letras_adivinadas:
                    print ("Esa leta ya la dijiste, ehh")
                elif letra in palabra_secreta:
                    letras_adivinadas.append(letra)
                    ganaste = actualizar_juego(palabra_secreta,letras_adivinadas)
                else :
                    letras_adivinadas.append(letra)
                    partes_cuerpo[errores]()
                    errores += 1
    adivinar.goto(0,-250)

    if ganaste:
        adivinar.color("purple")
        adivinar.write("¡SALVASTE A KAREL! :D", align="center", font=("Arial", 20, "bold"))
        adivinar.goto(0,-280)
        adivinar.write("¡Espero te haya gustado mi proyecto <3", align="center", font=("Arial", 20, "bold"))
    else:
        adivinar.color("red")
        adivinar.write(f"¡NO SALVASTE A KAREL D: La palabra era {palabra_secreta}", align="center", font=("Arial", 15, "bold"))
        adivinar.goto(0,-290)
        adivinar.write("No te rindas, son palabras con relación al curso... o tal vez no.", align="center", font=("sans", 10, "bold"))

juego()
turtle.done()