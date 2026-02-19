import discord
from discord.ext import commands
from utils.embeds import info, success
import datetime

class Miscellaneous(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    async def userinfo(self, ctx, member: discord.Member = None):
        """Get information about a user"""
        member = member or ctx.author
        
        created = member.created_at.strftime("%Y-%m-%d")
        joined = member.joined_at.strftime("%Y-%m-%d")
        
        info_text = f"""
**ID:** {member.id}
**Created:** {created}
**Joined:** {joined}
**Status:** {str(member.status).title()}
**Top Role:** {member.top_role.mention}
        """
        await ctx.send(embed=info(f"User Info - {member}", info_text))

    @commands.hybrid_command()
    async def avatar(self, ctx, member: discord.Member = None):
        """Get a user's avatar"""
        member = member or ctx.author
        embed = discord.Embed(title=f"{member}'s Avatar")
        embed.set_image(url=member.avatar.url if member.avatar else member.default_avatar.url)
        await ctx.send(embed=embed)

    @commands.hybrid_command()
    async def guildinfo(self, ctx):
        """Get server information"""
        guild = ctx.guild
        
        info_text = f"""
**Owner:** {guild.owner.mention}
**Members:** {guild.member_count}
**Channels:** {len(guild.channels)}
**Roles:** {len(guild.roles)}
**Created:** {guild.created_at.strftime("%Y-%m-%d")}
**Verification Level:** {str(guild.verification_level).title()}
        """
        await ctx.send(embed=info(f"Guild Info - {guild.name}", info_text))

    @commands.hybrid_command()
    async def uptime(self, ctx):
        """Check bot uptime"""
        uptime = datetime.datetime.now() - self.bot.launch_time if hasattr(self.bot, 'launch_time') else datetime.timedelta(0)
        days = uptime.days
        hours, remainder = divmod(uptime.seconds, 3600)
        minutes, seconds = divmod(remainder, 60)
        
        await ctx.send(embed=info("Uptime", f"{days}d {hours}h {minutes}m {seconds}s"))

    @commands.hybrid_command()
    async def ping(self, ctx):
        """Check bot latency"""
        await ctx.send(embed=info("Pong!", f"{round(self.bot.latency*1000)}ms"))

    @commands.hybrid_command()
    async def report(self, ctx, member: discord.Member, *, reason: str):
        """Report a member"""
        await ctx.send(embed=success("Report Submitted", f"Your report about {member.mention} has been submitted."))

    @commands.hybrid_command()
    async def suggest(self, ctx, *, suggestion: str):
        """Submit a suggestion"""
        await ctx.send(embed=success("Suggestion Submitted", "Thank you for your suggestion!"))

async def setup(bot):
    await bot.add_cog(Miscellaneous(bot))
