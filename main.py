import discord
from weather import get_weather
import requests
from discord.ext import commands
from discord import app_commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    print(f"Im ready ")
    await bot.tree.sync()


@bot.event
async def on_message(message):
    if message.author == bot.user:
        return


@bot.tree.command(name="weather",description="Get Information about the city that you want")
async def weather_command(interaction, city:str):
    result = get_weather(city)
    await interaction.response.send_message(result)

bot.run("*******************************************")


