import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import asyncio
import datetime

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="%", intents=intents)
bot.launch_time = datetime.datetime.now()

async def load_cogs():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py') and filename != '__init__.py':
            await bot.load_extension(f'cogs.{filename[:-3]}')

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands")
    except Exception as e:
        print(e)

async def main():
    await load_cogs()
    await bot.start(os.getenv("TOKEN"))

asyncio.run(main())
