import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    if member.joined_at is None:
        await ctx.send(f'{member} has no join date.')
    else:
        await ctx.send(f'{member} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def password(ctx, length = 10):
    elements = "+-/*!&$#?=@<>abcdefghijklmnopqrstuvwxyz1234567890"
    result = ""
    for i in range(length):
        result += random.choice(elements)
    await ctx.send(result)

@bot.command()
async def coin(ctx):
    await ctx.send(random.choice(["Cara", "Coroa"]))

@bot.command()
async def dice(ctx, sides = 6):
    await ctx.send("🎲 " + str(random.randint(1, sides)))

@bot.command()
async def reverse(ctx, *, text):
    await ctx.send(text[::-1])

@bot.command()
async def emoji(ctx):
    await ctx.send(random.choice(["😀", "🔥", "🐶", "🎮", "🚀", "🍕"]))

bot.run("COLE_O_TOKEN_AQUI")
