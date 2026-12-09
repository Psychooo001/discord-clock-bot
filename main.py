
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
    description="Add emoji reactions to an existing message"
)
@app_commands.describe(
    message_id="ID of the message to react to",
    text="Text to convert into emoji reactions"
)
async def reactemoji(
    interaction: discord.Interaction,
    message_id: str,
    text: str
):
    await interaction.response.defer(ephemeral=True)

    try:
        msg_id = int(message_id)

        channel = interaction.channel
        if channel is None:
            raise ValueError("Channel not found")

        message = await channel.fetch_message(msg_id)

        for char in text.lower():
            emoji = emoji_map.get(char)

            if emoji:
                try:
                    await message.add_reaction(emoji)
                except discord.HTTPException:
                    continue

        await interaction.followup.send(
            "Emoji reactions added successfully!",
            ephemeral=True
        )

    except (ValueError, discord.NotFound):
        await interaction.followup.send(
            "Invalid message ID or message not found.",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "I don't have permission to access or react to that message.",
            ephemeral=True
        )

client.run(TOKEN)
