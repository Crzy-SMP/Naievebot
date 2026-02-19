import discord
from discord.ext import commands
from discord import app_commands, utils
from database import warnings
from utils.embeds import success, error, warn
import datetime

class AdvancedModeration(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def timeout(self, ctx, member: discord.Member, duration: int, *, reason="No reason provided"):
        """Timeout a member for a specified duration (in minutes)"""
        try:
            await member.timeout(datetime.timedelta(minutes=duration), reason=reason)
            await ctx.send(embed=success("Timeout Applied", f"{member.mention} has been timed out for {duration} minutes.\nReason: {reason}"))
        except discord.Forbidden:
            await ctx.send(embed=error("Timeout Failed", "I cannot timeout this member."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def remove_timeout(self, ctx, member: discord.Member):
        """Remove timeout from a member"""
        try:
            await member.timeout(None)
            await ctx.send(embed=success("Timeout Removed", f"Timeout removed from {member.mention}."))
        except discord.Forbidden:
            await ctx.send(embed=error("Failed", "I cannot remove timeout from this member."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def mute(self, ctx, member: discord.Member):
        """Mute a member in all voice channels"""
        try:
            await member.edit(mute=True)
            await ctx.send(embed=success("Muted", f"{member.mention} has been muted."))
        except discord.Forbidden:
            await ctx.send(embed=error("Mute Failed", "I cannot mute this member."))

    @commands.hybrid_command()
    @commands.has_permissions(moderate_members=True)
    async def unmute(self, ctx, member: discord.Member):
        """Unmute a member in all voice channels"""
        try:
            await member.edit(mute=False)
            await ctx.send(embed=success("Unmuted", f"{member.mention} has been unmuted."))
        except discord.Forbidden:
            await ctx.send(embed=error("Unmute Failed", "I cannot unmute this member."))

    @commands.hybrid_command()
    @commands.has_permissions(manage_messages=True)
    async def purge(self, ctx, amount: int):
        """Delete a specified number of messages"""
        if amount > 100:
            await ctx.send(embed=error("Limit Exceeded", "Cannot delete more than 100 messages at once."))
            return
        try:
            deleted = await ctx.channel.purge(limit=amount)
            await ctx.send(embed=success("Purged", f"Deleted {len(deleted)} messages."), delete_after=5)
        except discord.Forbidden:
            await ctx.send(embed=error("Purge Failed", "I cannot delete messages in this channel."))

    @commands.hybrid_command()
    @commands.has_permissions(manage_roles=True)
    async def addrole(self, ctx, member: discord.Member, *, role: discord.Role):
        """Add a role to a member"""
        try:
            await member.add_roles(role)
            await ctx.send(embed=success("Role Added", f"Added {role.mention} to {member.mention}."))
        except discord.Forbidden:
            await ctx.send(embed=error("Role Failed", "I cannot add this role."))

    @commands.hybrid_command()
    @commands.has_permissions(manage_roles=True)
    async def removerole(self, ctx, member: discord.Member, *, role: discord.Role):
        """Remove a role from a member"""
        try:
            await member.remove_roles(role)
            await ctx.send(embed=success("Role Removed", f"Removed {role.mention} from {member.mention}."))
        except discord.Forbidden:
            await ctx.send(embed=error("Role Failed", "I cannot remove this role."))

    @commands.hybrid_command()
    @commands.has_permissions(ban_members=True)
    async def softban(self, ctx, member: discord.Member, *, reason="No reason provided"):
        """Softban a member (ban and unban to delete messages)"""
        try:
            await member.ban(reason=f"Softban: {reason}")
            await ctx.guild.unban(member)
            await ctx.send(embed=success("Softban Applied", f"{member} has been softbanned.\nReason: {reason}"))
        except discord.Forbidden:
            await ctx.send(embed=error("Softban Failed", "I cannot softban this member."))

async def setup(bot):
    await bot.add_cog(AdvancedModeration(bot))
