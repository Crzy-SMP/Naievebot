import discord
from discord.ext import commands
from database import levels, db
from utils.embeds import success, info, error
import random

class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.reactions = db["reactions"]

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot or not message.guild:
            return

        xp_data = levels.find_one({"guild_id": message.guild.id, "user_id": message.author.id})
        if not xp_data:
            levels.insert_one({"guild_id": message.guild.id, "user_id": message.author.id, "xp": 1, "level": 1})
        else:
            new_xp = xp_data["xp"] + 1
            new_level = xp_data["level"]
            if new_xp >= new_level * 20:
                new_level += 1
                await message.channel.send(embed=success("Level Up!", f"🎉 {message.author.mention} leveled up to level {new_level}!"))
            levels.update_one(
                {"guild_id": message.guild.id, "user_id": message.author.id},
                {"$set": {"xp": new_xp, "level": new_level}}
            )

    @commands.hybrid_command()
    async def level(self, ctx, member: discord.Member = None):
        """Check your or someone's level"""
        member = member or ctx.author
        data = levels.find_one({"guild_id": ctx.guild.id, "user_id": member.id})
        xp = data["xp"] if data else 0
        level = data["level"] if data else 1
        await ctx.send(embed=info("Level Info", f"{member} is level {level} with {xp} XP."))

    @commands.hybrid_command()
    async def leaderboard(self, ctx, page: int = 1):
        """View the server leaderboard"""
        all_data = list(levels.find({"guild_id": ctx.guild.id}).sort("level", -1).limit(10))
        if not all_data:
            await ctx.send(embed=info("Leaderboard", "No data yet."))
            return
        
        board_text = "\n".join([f"{i+1}. <@{data['user_id']}> - Level {data['level']} ({data['xp']} XP)" for i, data in enumerate(all_data)])
        await ctx.send(embed=info("Leaderboard", board_text))

    @commands.hybrid_command()
    async def coin_flip(self, ctx):
        """Flip a coin"""
        result = random.choice(["Heads", "Tails"])
        await ctx.send(embed=info("Coin Flip", f"**{result}**! 🪙"))

    @commands.hybrid_command()
    async def dice(self, ctx):
        """Roll a dice (1-6)"""
        roll = random.randint(1, 6)
        await ctx.send(embed=info("Dice Roll", f"You rolled a **{roll}**! 🎲"))

    @commands.hybrid_command()
    async def roulette(self, ctx):
        """Play Russian roulette (1 in 6 chance to lose)"""
        if random.randint(1, 6) == 1:
            await ctx.send(embed=error("Roulette", f"{ctx.author.mention} lost! 💀"))
        else:
            await ctx.send(embed=success("Roulette", f"{ctx.author.mention} survived! 🎉"))

    @commands.hybrid_command()
    async def eightball(self, ctx, *, question: str):
        """Ask the magic 8-ball"""
        responses = [
            "Yes, definitely!",
            "No, not likely.",
            "Maybe...",
            "Cannot predict now.",
            "Ask again later.",
            "All signs point to yes.",
            "Very doubtful.",
            "Outlook good!"
        ]
        await ctx.send(embed=info("🎱 Magic 8-Ball", random.choice(responses)))

    @commands.hybrid_command()
    async def joke(self, ctx):
        """Tell a joke"""
        jokes = [
            "Why don't skeletons fight each other? They don't have the guts.",
            "What do you call a fake noodle? An impasta!",
            "Why did the scarecrow win an award? He was outstanding in his field.",
            "What do you call cheese that isn't yours? Nacho cheese!"
        ]
        await ctx.send(embed=info("😂 Joke", random.choice(jokes)))

    @commands.hybrid_command()
    async def hug(self, ctx, member: discord.Member):
        """Hug a member"""
        await ctx.send(embed=success("Hug", f"{ctx.author.mention} hugged {member.mention}! 🤗"))

    @commands.hybrid_command()
    async def kiss(self, ctx, member: discord.Member):
        """Kiss a member"""
        await ctx.send(embed=success("Kiss", f"{ctx.author.mention} kissed {member.mention}! 😘"))

    @commands.hybrid_command()
    async def slap(self, ctx, member: discord.Member):
        """Slap a member"""
        await ctx.send(embed=success("Slap", f"{ctx.author.mention} slapped {member.mention}! 👋"))

async def setup(bot):
    await bot.add_cog(Fun(bot))
