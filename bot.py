import discord
from discord.ext import commands
import asyncio

TOKEN = "MTQ5NTAzMTAxNzkxMDcwMjIwMA.GpPe0L.AFLgYz4bSbjmHNJ5qKi9CDjVYptveaI5AWTf7M"
GUILD_ID = 1393203832733040792
VOICE_CHANNEL_ID = 1489715181977206895

intents = discord.Intents.default()
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

STREAM_URL = "https://stream-uk1.radioparadise.com/mp3-128"

@bot.event
async def on_ready():
    print("Bot online 🎧")

    guild = bot.get_guild(GUILD_ID)
    channel = guild.get_channel(VOICE_CHANNEL_ID)

    vc = await channel.connect()

    while True:
        try:
            if not vc.is_playing():
                vc.play(discord.FFmpegPCMAudio(STREAM_URL))
        except:
            vc = await channel.connect()

        await asyncio.sleep(15)

bot.run(TOKEN)
