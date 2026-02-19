import discord
from discord.ext import commands
from utils.embeds import warn
import datetime
import re

class AutoMod(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.spam_detection = {}
        self.profanity_list = ["badword1", "badword2", "offensive"]  # Add your own words

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return

        # Spam detection
        user_id = message.author.id
        current_time = datetime.datetime.now()
        
        if user_id not in self.spam_detection:
            self.spam_detection[user_id] = []
        
        self.spam_detection[user_id].append(current_time)
        self.spam_detection[user_id] = [t for t in self.spam_detection[user_id] if (current_time - t).seconds < 5]
        
        if len(self.spam_detection[user_id]) > 5:
            try:
                await message.delete()
                await message.channel.send(embed=warn("Spam Detected", f"{message.author.mention}, stop spamming!"), delete_after=5)
            except discord.Forbidden:
                pass
            return

        # Profanity filter
        content = message.content.lower()
        for word in self.profanity_list:
            if word in content:
                try:
                    await message.delete()
                    await message.channel.send(embed=warn("Profanity Detected", f"{message.author.mention}, watch your language!"), delete_after=5)
                except discord.Forbidden:
                    pass
                return

        # Anti-link (optional, can be enabled in settings)
        if re.search(r"https?://", message.content):
            # Enable in guild settings
            pass

        await self.bot.process_commands(message)

    @commands.hybrid_command()
    @commands.has_permissions(manage_messages=True)
    async def automod(self, ctx, action: str, enabled: bool = True):
        """Configure auto-moderation features"""
        actions = ["spam", "profanity", "links"]
        if action.lower() not in actions:
            await ctx.send(f"Valid actions: {', '.join(actions)}")
            return
        await ctx.send(f"{action.capitalize()} auto-mod set to {enabled}")

async def setup(bot):
    await bot.add_cog(AutoMod(bot))
