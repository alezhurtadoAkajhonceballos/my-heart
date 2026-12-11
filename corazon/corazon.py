import turtle
import math
import random
import time

# --- CONFIGURACIÓN DE LA PANTALLA ---
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Corazón, Explosión y Te Amo")
screen.setup(width=800, height=600)

# --- FASE 1: DIBUJAR EL CORAZÓN CON ESTRELLAS ---
t = turtle.Turtle()
t.speed(0)
t.hideturtle()
t.pensize(1)
t.penup()

# Lista de colores para el corazón
colores = ["red", "blue", "lime", "yellow", "cyan", "magenta", "orange", "pink"]

# Bucle para dibujar el corazón (basado en tu código)
for i in range(120):
    angle = i * (math.pi * 2) / 120
    
    # Fórmulas matemáticas del corazón
    x = 16 * (math.sin(angle) ** 3) * 12
    y = (13 * math.cos(angle) - 5 * math.cos(2 * angle) 
         - 2 * math.cos(3 * angle) - math.cos(4 * angle)) * 12
    
    # Ir al centro y trazar la línea hacia el borde del corazón
    t.goto(0, 0)
    t.color(random.choice(colores))
    t.pendown()
    t.goto(x, y)
    t.penup()
    
    # Dibujar la estrella al final de cada línea
    t.pendown()
    for _ in range(8):
        t.forward(5)
        t.backward(5)
        t.right(45)
    t.penup()

# Ocultar el cursor principal del corazón
t.hideturtle()

# Pequeña pausa para que se aprecie el corazón terminado
time.sleep(1)

# --- FASE 2: LA EXPLOSIÓN ---
exp = turtle.Turtle()
exp.speed(0)
exp.hideturtle()
exp.penup()
exp.pensize(2)

# Colores para la explosión (incluyendo dorado y blanco para que brille)
colores_explosion = colores + ["#FFD700", "white", "gold"]

# Crear la explosión con múltiples partículas desde el centro
for _ in range(80): # 80 partículas
    exp.goto(0, 0)
    exp.color(random.choice(colores_explosion))
    
    # Dirección y distancia aleatoria para la explosión
    angulo_explosion = random.uniform(0, 2 * math.pi)
    distancia = random.randint(50, 300)
    
    exp.pendown()
    exp.goto(distancia * math.cos(angulo_explosion), distancia * math.sin(angulo_explosion))
    
    # Dibujar una pequeña estrella o chispa en la punta de la explosión
    for _ in range(4):
        exp.forward(4)
        exp.backward(4)
        exp.right(90)
    exp.penup()

exp.hideturtle()

# Pausa antes de mostrar el texto
time.sleep(0.5)

# --- FASE 3: TEXTO "¡TE AMO!" EN DORADO ---
texto = turtle.Turtle()
texto.speed(0)
texto.hideturtle()
texto.penup()
texto.goto(0, -280) # Posicionar debajo del corazón

# Color dorado en formato hexadecimal
texto.color("#FFD700") 

# Escribir el mensaje
texto.write("¡TE AMO!", align="center", font=("Arial", 50, "bold"))

# Mantener la ventana abierta al final
turtle.done()