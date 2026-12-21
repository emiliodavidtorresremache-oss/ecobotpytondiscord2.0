import discord
from discord.ext import commands
from ecobot import evaluar_objeto

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"We have logged in as {bot.user}")
 
@bot.command()
async def reciclar(ctx, *, objeto):
    respuesta = evaluar_objeto(objeto)
    await ctx.send(respuesta)

@bot.command()
@commands.is_owner()
async def apagar(ctx):
    await ctx.send("🔌 Apagando el bot... ¡Hasta pronto!")
    await bot.close()

# Manejo de error por si otra persona intenta usar el comando
@apagar.error
async def apagar_error(ctx, error):
    if isinstance(error, commands.NotOwner):
        await ctx.send("❌ Solo el dueño del bot puede usar este comando.")

bot.run("Tu token de discord va aqui")
