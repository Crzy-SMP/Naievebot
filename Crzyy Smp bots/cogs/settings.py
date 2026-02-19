import discord
from discord.ext import commands
from utils.embeds import success, info
from database import db

class Settings(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.guild_settings = db["guild_settings"]

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def prefix(self, ctx, new_prefix: str):
        """Change the server prefix"""
        self.guild_settings.update_one(
            {"guild_id": ctx.guild.id},
            {"$set": {"prefix": new_prefix}},
            upsert=True
        )
        await ctx.send(embed=success("Prefix Updated", f"Prefix changed to `{new_prefix}`"))

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def welcome(self, ctx, *, message: str):
        """Set welcome message"""
        self.guild_settings.update_one(
            {"guild_id": ctx.guild.id},
            {"$set": {"welcome_message": message}},
            upsert=True
        )
        await ctx.send(embed=success("Welcome Message Set", "New members will see this message!"))

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def autorole(self, ctx, *, role: discord.Role):
        """Set auto-assign role for new members"""
        self.guild_settings.update_one(
            {"guild_id": ctx.guild.id},
            {"$set": {"autorole": role.id}},
            upsert=True
        )
        await ctx.send(embed=success("Auto Role Set", f"{role.mention} will be assigned to new members"))

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def modlog(self, ctx, *, channel: discord.TextChannel):
        """Set moderation log channel"""
        self.guild_settings.update_one(
            {"guild_id": ctx.guild.id},
            {"$set": {"modlog_channel": channel.id}},
            upsert=True
        )
        await ctx.send(embed=success("Modlog Channel Set", f"Mod actions will be logged in {channel.mention}"))

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def settings(self, ctx):
        """View current server settings"""
        settings = self.guild_settings.find_one({"guild_id": ctx.guild.id}) or {}
        
        settings_text = f"""
**Prefix:** `{settings.get('prefix', '%')}`
**Welcome Message:** {settings.get('welcome_message', 'Not set')}
**Auto Role:** {settings.get('autorole', 'Not set')}
**Modlog Channel:** {settings.get('modlog_channel', 'Not set')}
        """
        await ctx.send(embed=info("Server Settings", settings_text))

async def setup(bot):
    await bot.add_cog(Settings(bot))
