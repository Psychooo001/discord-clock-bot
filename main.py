
import discord
from discord import app_commands
import os

TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

emoji_map = {
    "a": "🅰️",
    "b": "🇧",
    "c": "🇨",
    "d": "🇩",
    "e": "🇪",
    "f": "🇫",
    "g": "🇬",
    "h": "🇭",
    "i": "🇮",
    "j": "🇯",
    "k": "🇰",
    "l": "🇱",
    "m": "🇲",
    "n": "🇳",
    "o": "🅾️",
    "p": "🇵",
    "q": "🇶",
    "r": "🇷",
    "s": "🇸",
    "t": "🇹",
    "u": "🇺",
    "v": "🇻",
    "w": "🇼",
    "x": "🇽",
    "y": "🇾",
    "z": "🇿"
}

@client.event
async def on_ready():
    await tree.sync()
    print(f"Bot online: {client.user}")

@tree.command(
    name="reactemoji",
    description="Convert text into emoji reactions"
)
@app_commands.describe(text="Enter your text")
async def reactemoji(
    interaction: discord.Interaction,
    text: str
):
    await interaction.response.defer(ephemeral=True)

    message = await interaction.channel.send(text)

    for char in text.lower():
        emoji = emoji_map.get(char)

        if emoji:
            try:
                await message.add_reaction(emoji)
            except discord.HTTPException:
                pass

    await interaction.followup.send(
        "Emoji reactions added!",
        ephemeral=True
    )

client.run(TOKEN)
