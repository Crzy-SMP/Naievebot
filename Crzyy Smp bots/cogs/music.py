import discord
from discord.ext import commands
from utils.embeds import success, error, info
import asyncio

class Music(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queues = {}
        self.now_playing = {}

    def get_queue(self, guild_id):
        if guild_id not in self.queues:
            self.queues[guild_id] = []
        return self.queues[guild_id]

    @commands.hybrid_command()
    async def join(self, ctx) -> None:
        """Join your voice channel."""
        if not ctx.author.voice:
            await ctx.send(embed=error("Error", "You must be in a voice channel!"))
            return

        try:
            await ctx.author.voice.channel.connect()
            await ctx.send(embed=success("Joined", f"Joined {ctx.author.voice.channel.name}"))
        except discord.ClientException:
            await ctx.send(embed=error("Error", "Already in a voice channel!"))

    @commands.hybrid_command()
    async def leave(self, ctx) -> None:
        """Leave the voice channel."""
        if not ctx.voice_client:
            await ctx.send(embed=error("Error", "Not in a voice channel!"))
            return

        await ctx.voice_client.disconnect()
        guild_id = ctx.guild.id
        if guild_id in self.queues:
            self.queues[guild_id] = []
        await ctx.send(embed=success("Left", "Disconnected from voice."))

    @commands.hybrid_command()
    async def play(self, ctx, *, query: str) -> None:
        """Play a song (basic - add YouTube URLs or song names)."""
        if not ctx.voice_client:
            await ctx.send(embed=error("Error", "Not in a voice channel! Use `/join` first."))
            return

        try:
            # Simple approach: users provide YouTube URLs
            if "youtube.com" in query or "youtu.be" in query:
                source = await discord.FFmpegOpusAudio.from_probe(query)
                ctx.voice_client.play(source)
                await ctx.send(embed=success("Now Playing", f"Playing: {query}"))
            else:
                await ctx.send(embed=error("Error", "Please provide a valid YouTube URL"))
        except Exception as e:
            await ctx.send(embed=error("Error", f"Failed to play: {str(e)}"))

    @commands.hybrid_command()
    async def pause(self, ctx) -> None:
        """Pause playback."""
        if not ctx.voice_client or not ctx.voice_client.is_playing():
            await ctx.send(embed=error("Error", "Nothing is playing!"))
            return

        ctx.voice_client.pause()
        await ctx.send(embed=success("Paused", "Playback paused"))

    @commands.hybrid_command()
    async def resume(self, ctx) -> None:
        """Resume playback."""
        if not ctx.voice_client or not ctx.voice_client.is_paused():
            await ctx.send(embed=error("Error", "Nothing to resume!"))
            return

        ctx.voice_client.resume()
        await ctx.send(embed=success("Resumed", "Playback resumed"))

    @commands.hybrid_command()
    async def skip(self, ctx) -> None:
        """Skip the current track."""
        if not ctx.voice_client or not ctx.voice_client.is_playing():
            await ctx.send(embed=error("Error", "Nothing is playing!"))
            return

        ctx.voice_client.stop()
        await ctx.send(embed=success("Skipped", "Track skipped"))

    @commands.hybrid_command()
    async def stop(self, ctx) -> None:
        """Stop music and clear queue."""
        if not ctx.voice_client:
            await ctx.send(embed=error("Error", "Not in a voice channel!"))
            return

        ctx.voice_client.stop()
        guild_id = ctx.guild.id
        if guild_id in self.queues:
            self.queues[guild_id] = []
        await ctx.send(embed=success("Stopped", "Music stopped and queue cleared."))

async def setup(bot):
    await bot.add_cog(Music(bot))
