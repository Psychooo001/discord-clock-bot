

import os
import discord
from discord import app_commands

# Bot token from bot-hosting.net environment variables
TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Unicode alphabet reactions
emoji_map = {
    chr(letter): chr(0x1F1E6 + letter - ord("a"))
    for letter in range(ord("a"), ord("z") + 1)
}

# Space reaction
emoji_map[" "] = "⬜"

# Number reactions
for number in range(10):
    emoji_map[str(number)] = f"{number}\uFE0F\u20E3"


# Register slash commands when bot starts
@client.event
async def on_ready():
    try:
        synced = await tree.sync()
        print(f"Synced {len(synced)} slash commands.")
        print(f"Bot online: {client.user}")
    except Exception as error:
        print(f"Command sync error: {error}")


# COMMAND 1: Add reactions to an existing message
@tree.command(
    name="reactemoji",
    description="Add Unicode reactions to an existing message"
)
@app_commands.describe(
    message_id="ID of the existing message",
    text="Text to convert into reactions"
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
            await interaction.followup.send(
                "Channel not found.",
                ephemeral=True
            )
            return

        message = await channel.fetch_message(msg_id)

        added = 0
        skipped = 0

        for char in text.lower():
            emoji = emoji_map.get(char)

            if emoji is None:
                skipped += 1
                continue

            try:
                await message.add_reaction(emoji)
                added += 1

            except discord.HTTPException:
                skipped += 1

        await interaction.followup.send(
            f"Finished! Added {added} reactions. "
            f"Skipped {skipped} characters.",
            ephemeral=True
        )

    except ValueError:
        await interaction.followup.send(
            "Please enter a valid message ID.",
            ephemeral=True
        )

    except discord.NotFound:
        await interaction.followup.send(
            "Message not found.",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "The bot needs View Channel, Read Message History "
            "and Add Reactions permissions.",
            ephemeral=True
        )

    except discord.HTTPException:
        await interaction.followup.send(
            "Discord could not complete the reaction request.",
            ephemeral=True
        )


# COMMAND 2: Send text directly into the channel
@tree.command(
    name="sendtext",
    description="Send your text directly into the channel"
)
@app_commands.describe(
    text="The text you want the bot to send"
)
async def sendtext(
    interaction: discord.Interaction,
    text: str
):
    if len(text) > 2000:
        await interaction.response.send_message(
            "Your text is too long. Maximum is 2000 characters.",
            ephemeral=True
        )
        return

    if interaction.channel is None:
        await interaction.response.send_message(
            "Channel not found.",
            ephemeral=True
        )
        return

    try:
        await interaction.channel.send(
            text,
            allowed_mentions=discord.AllowedMentions.none()
        )

        await interaction.response.send_message(
            "Your text has been sent!",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.response.send_message(
            "The bot needs permission to send messages.",
            ephemeral=True
        )

    except discord.HTTPException:
        await interaction.response.send_message(
            "Could not send your message.",
            ephemeral=True
        )


# Start bot
client.run(TOKEN)
