import discord
from discord.ext import commands
from database import warnings
from utils.embeds import success, error, warn

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    @commands.has_permissions(kick_members=True)
    async def kick(self, ctx, member: discord.Member, *, reason=None):
        """Kick a member"""
        try:
            await member.kick(reason=reason)
            await ctx.send(embed=success("Kick Successful", f"{member} has been kicked."))
        except discord.Forbidden:
            await ctx.send(embed=error("Kick Failed", "I cannot kick this member."))

    @commands.hybrid_command()
    @commands.has_permissions(ban_members=True)
    async def ban(self, ctx, member: discord.Member, *, reason=None):
        """Ban a member"""
        try:
            await member.ban(reason=reason)
            await ctx.send(embed=success("Ban Successful", f"{member} has been banned."))
        except discord.Forbidden:
            await ctx.send(embed=error("Ban Failed", "I cannot ban this member."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def warn(self, ctx, member: discord.Member, *, reason="No reason provided"):
        """Warn a member"""
        warnings.insert_one({
            "guild_id": ctx.guild.id,
            "user_id": member.id,
            "reason": reason
        })
        count = warnings.count_documents({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        })
        await ctx.send(embed=warn("User Warned", f"{member} has {count} warning(s)."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def removewarn(self, ctx, member: discord.Member):
        """Remove the most recent warning from a member"""
        doc = warnings.find_one({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        })
        
        if not doc:
            await ctx.send(embed=error("Error", f"{member} has no warnings."))
            return
        
        warnings.delete_one({"_id": doc["_id"]})
        count = warnings.count_documents({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        })
        await ctx.send(embed=success("Warning Removed", f"Removed 1 warning from {member}. They now have {count} warning(s)."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def clearwarns(self, ctx, member: discord.Member):
        """Clear all warnings from a member"""
        count = warnings.count_documents({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        })
        
        if count == 0:
            await ctx.send(embed=error("Error", f"{member} has no warnings."))
            return
        
        warnings.delete_many({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        })
        await ctx.send(embed=success("Warnings Cleared", f"Cleared {count} warning(s) from {member}."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def warnings(self, ctx, member: discord.Member):
        """Check warnings for a member"""
        user_warnings = list(warnings.find({
            "guild_id": ctx.guild.id,
            "user_id": member.id
        }))
        
        if not user_warnings:
            await ctx.send(embed=success("Warnings", f"{member} has no warnings!"))
            return
        
        warn_text = "\n".join([f"{i+1}. {w['reason']}" for i, w in enumerate(user_warnings)])
        await ctx.send(embed=warn("Warnings", f"**{member}** has {len(user_warnings)} warning(s):\n{warn_text}"))

async def setup(bot):
    await bot.add_cog(Moderation(bot))
