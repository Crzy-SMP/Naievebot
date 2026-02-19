import discord
from discord.ext import commands
from utils.embeds import info
from database import db
import datetime

class Logging(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.logs_collection = db["logs"]

    @commands.Cog.listener()
    async def on_member_join(self, member):
        """Log member joins"""
        log_entry = {
            "guild_id": member.guild.id,
            "user_id": member.id,
            "username": str(member),
            "action": "member_join",
            "timestamp": datetime.datetime.now()
        }
        self.logs_collection.insert_one(log_entry)

    @commands.Cog.listener()
    async def on_member_remove(self, member):
        """Log member leaves"""
        log_entry = {
            "guild_id": member.guild.id,
            "user_id": member.id,
            "username": str(member),
            "action": "member_leave",
            "timestamp": datetime.datetime.now()
        }
        self.logs_collection.insert_one(log_entry)

    @commands.Cog.listener()
    async def on_message_delete(self, message):
        """Log deleted messages"""
        if message.author.bot:
            return
        log_entry = {
            "guild_id": message.guild.id if message.guild else None,
            "user_id": message.author.id,
            "username": str(message.author),
            "action": "message_delete",
            "content": message.content[:100],
            "timestamp": datetime.datetime.now()
        }
        self.logs_collection.insert_one(log_entry)

    @commands.Cog.listener()
    async def on_message_edit(self, before, after):
        """Log edited messages"""
        if after.author.bot:
            return
        log_entry = {
            "guild_id": after.guild.id if after.guild else None,
            "user_id": after.author.id,
            "username": str(after.author),
            "action": "message_edit",
            "before": before.content[:100],
            "after": after.content[:100],
            "timestamp": datetime.datetime.now()
        }
        self.logs_collection.insert_one(log_entry)

    @commands.hybrid_command()
    @commands.has_permissions(administrator=True)
    async def logs(self, ctx, limit: int = 10):
        """View recent server logs"""
        logs = list(self.logs_collection.find(
            {"guild_id": ctx.guild.id}
        ).sort("timestamp", -1).limit(limit))
        
        if not logs:
            await ctx.send(embed=info("Logs", "No logs found."))
            return
        
        log_text = "\n".join([f"[{log['action']}] {log['username']}" for log in logs])
        await ctx.send(embed=info("Recent Logs", log_text))

async def setup(bot):
    await bot.add_cog(Logging(bot))
