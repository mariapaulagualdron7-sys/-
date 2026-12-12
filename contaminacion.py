# Abrir la terminal con (ctrl + ñ) o view terminal
# para hacer la importación de cualquier libreria es así:
# pip install NOMBRELIBRERIA
import discord  # pip install discord

# me estoy trayendo los permisos por defecto de un bot
from discord.ext import commands

# aca estoy trayendo todos los permisos por defecto
intents = discord.Intents.default()
# le indico que el parametro de leer los mensajes este activado
intents.message_content = True

# creo mi bot y le coloco el prefijo que me sirve para que si alguien
# se quiere comunicar con el bot lo primero que debe tener el mensaje
# es el caracter que asigne como prefijo ej: $hola
# le digo que los permisos del bot son los ya creados arriba
bot = commands.Bot(command_prefix="$", intents=intents)


# decoradores, los decoradores me sirven a mi para modificar o
# añadir una funcionalidad extra a la función de abajo
@bot.event
# async = una función asincronica, que se ejecutara en el momento
# le colocamos esto para que cuando suceda el evento el programa
# no se caiga y entienda que se esta ejecutando
async def on_ready():
    # f string es para que en una cadena coloquemos variables
    # entre llaves
    print(f"Tu bot {bot.user} esta en linea")



@bot.command()
async def contaminacion(ctx):
    await ctx.send(
        "Contaminacion en Bogota y la Sabana de Bogota: "
        "Miles de toneladas de residuos llegan a rellenos como Dona Juana y municipios de la Sabana "
        "tambien enfrentan retos por residuos mal separados. Separar en casa desde joven ayuda a cuidar el agua, el suelo y el aire."
    )



@bot.command()
async def microplasticos(ctx):
    await ctx.send(
        "Ideas para reducir microplasticos desde casa:\n"
        "1. Lava la ropa sintetica (poliester o nailon) con agua fria y en ciclos cortos.\n"
        "2. Evita secar prendas sinteticas en secadora a altas temperaturas.\n"
        "3. Cambia botellas plasticas desechables por un termo reutilizable.\n"
        "4. Evita calentar comida en recipientes plasticos dentro del microondas.\n"
        "5. Usa esponjas naturales o cepillos de madera en lugar de esponjas plasticas."
    )



@bot.command()
async def paso1(ctx):
    with open("imagenes/contaminacion1.jpg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(
        "Paso 1: Observa que residuos produces en casa y reduce lo innecesario (botellas de un solo uso, cubiertos desechables y lavados excesivos).",
        file=picture,
    )


@bot.command()
async def paso2(ctx):
    with open("imagenes/contaminacion2.jpg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(
        "Paso 2: Separa en 3 bolsas en Bogota y la Sabana: blanca (aprovechables limpios y secos), verde (organicos como cascaras) y negra (no aprovechables).",   
        file=picture,
    )


@bot.command()
async def paso3(ctx):
    with open("imagenes/contaminacion3.jpg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(
        "Paso 3: Limpia y seca los envases reciclables para que no se dañen ni generen malos olores, y reutiliza lo que aun sirva.",
        file=picture,
    )


@bot.command()
async def paso4(ctx):
    with open("imagenes/contaminacion4.jpg", "rb") as f:
        picture = discord.File(f)
    await ctx.send(
        "Paso 4: Entrega la bolsa blanca a recicladores de oficio en los horarios de tu sector y lleva pilas o electronicos a puntos limpios.",
        file=picture,
    )


token = "pon tu token"
bot.run(token)