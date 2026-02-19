import discord
from discord.ext import commands

def info(title: str, description: str) -> discord.Embed:
    """Create an info embed (green)"""
    return discord.Embed(title=title, description=description, color=0x00ff00)

def success(title: str, description: str) -> discord.Embed:
    """Create a success embed (green)"""
    return discord.Embed(title=title, description=description, color=0x00ff00)

def error(title: str, description: str) -> discord.Embed:
    """Create an error embed (red)"""
    return discord.Embed(title=title, description=description, color=0xff0000)

def warn(title: str, description: str) -> discord.Embed:
    """Create a warning embed (yellow)"""
    return discord.Embed(title=title, description=description, color=0xffff00)

class Utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ping(self, ctx):
        await ctx.send(f"Pong! {round(self.bot.latency*1000)}ms")

    @commands.command()
    async def serverinfo(self, ctx):
        guild = ctx.guild
        embed = discord.Embed(title=f"{guild.name}", description=f"Server info", color=0x00ff00)
        embed.add_field(name="Members", value=guild.member_count)
        embed.add_field(name="Owner", value=guild.owner)
        embed.add_field(name="ID", value=guild.id)
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Utility(bot))
