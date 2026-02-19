import discord
from discord.ext import commands
from utils.embeds import success, error, info
from database import db

class Economy(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.economy = db["economy"]
        self.shop = db["shop"]

    def get_balance(self, user_id, guild_id):
        """Get user's balance"""
        user_data = self.economy.find_one({"user_id": user_id, "guild_id": guild_id})
        return user_data["balance"] if user_data else 0

    def add_balance(self, user_id, guild_id, amount):
        """Add money to user's balance"""
        self.economy.update_one(
            {"user_id": user_id, "guild_id": guild_id},
            {"$inc": {"balance": amount}},
            upsert=True
        )

    @commands.hybrid_command()
    async def balance(self, ctx, member: discord.Member = None):
        """Check balance"""
        member = member or ctx.author
        balance = self.get_balance(member.id, ctx.guild.id)
        await ctx.send(embed=info("Balance", f"{member.mention} has **${balance}**"))

    @commands.hybrid_command()
    async def work(self, ctx):
        """Earn money by working"""
        import random
        earnings = random.randint(50, 150)
        self.add_balance(ctx.author.id, ctx.guild.id, earnings)
        await ctx.send(embed=success("Work", f"You earned **${earnings}**!"))

    @commands.hybrid_command()
    async def daily(self, ctx):
        """Claim your daily reward"""
        self.add_balance(ctx.author.id, ctx.guild.id, 300)
        await ctx.send(embed=success("Daily Reward", f"You claimed **$300**!"))

    @commands.hybrid_command()
    async def pay(self, ctx, member: discord.Member, amount: int):
        """Transfer money to another member"""
        if amount <= 0:
            await ctx.send(embed=error("Error", "Amount must be positive."))
            return
        
        balance = self.get_balance(ctx.author.id, ctx.guild.id)
        if balance < amount:
            await ctx.send(embed=error("Error", "Insufficient funds."))
            return
        
        self.add_balance(ctx.author.id, ctx.guild.id, -amount)
        self.add_balance(member.id, ctx.guild.id, amount)
        await ctx.send(embed=success("Transfer", f"Sent **${amount}** to {member.mention}"))

    @commands.hybrid_command()
    async def shop(self, ctx):
        """View the shop"""
        items = list(self.shop.find({"guild_id": ctx.guild.id}).limit(10))
        if not items:
            await ctx.send(embed=info("Shop", "Shop is empty."))
            return
        
        shop_text = "\n".join([f"{item['name']} - **${item['price']}**" for item in items])
        await ctx.send(embed=info("Shop Items", shop_text))

    @commands.hybrid_command()
    async def buy(self, ctx, *, item_name: str):
        """Buy an item from the shop"""
        item = self.shop.find_one({"guild_id": ctx.guild.id, "name": item_name})
        if not item:
            await ctx.send(embed=error("Error", "Item not found."))
            return
        
        balance = self.get_balance(ctx.author.id, ctx.guild.id)
        if balance < item["price"]:
            await ctx.send(embed=error("Error", "Insufficient funds."))
            return
        
        self.add_balance(ctx.author.id, ctx.guild.id, -item["price"])
        await ctx.send(embed=success("Purchase", f"You bought **{item['name']}** for **${item['price']}**!"))

async def setup(bot):
    await bot.add_cog(Economy(bot))
