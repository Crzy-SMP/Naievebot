import discord
from discord.ext import commands
from utils.embeds import info

class Utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    async def commands_list(self, ctx):
        """Get list of all commands"""
        help_text = """
**Moderation:** kick, ban, warn, timeout, mute, purge, addrole, removerole, softban
**Fun:** level, leaderboard, coin_flip, dice, joke, hug, kiss, slap, eightball, roulette
**Economy:** balance, work, daily, pay, shop, buy
**Music:** join, leave, queue_list, skip, stop
**Utilities:** userinfo, avatar, guildinfo, uptime, ping, report, suggest
**Settings:** prefix, welcome, autorole, modlog, settings

Use `/command` or `%command` to run any command!
        """
        await ctx.send(embed=info("Commands List", help_text))

async def setup(bot):
    await bot.add_cog(Utility(bot))
