import discord
import asyncio
import os

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = 1420370112698912883

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True

client = discord.Client(intents=intents)

async def join_voice():
    await client.wait_until_ready()
    channel = client.get_channel(CHANNEL_ID)
    while True:
        try:
            if channel and channel.guild.voice_client is None:
                await channel.connect()
                print(f"Udah masuk voice: {channel.name}")
            elif channel and channel.guild.voice_client and channel.guild.voice_client.channel.id != CHANNEL_ID:
                await channel.guild.voice_client.move_to(channel)
        except Exception as e:
            print(f"Error: {e}")
        await asyncio.sleep(10)

@client.event
async def on_ready():
    print(f"Bot {client.user} ONLINE!")
    client.loop.create_task(join_voice())

client.run(TOKEN)