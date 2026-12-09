
import os
import discord
from discord import app_commands

# Get your bot token from the hosting service's environment variables
TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

# Unicode alphabet symbols
emoji_map = {
    chr(letter): chr(0x1F1E6 + letter - ord("a"))
    for letter in range(ord("a"), ord("z") + 1)
}

# Blank box for spaces
emoji_map[" "] = "⬜"

# Number symbols
emoji_map.update({
    "0": "0️⃣",
    "1": "1️⃣",
    "2": "2️⃣",
    "3": "3️⃣",
    "4": "4️⃣",
    "5": "5️⃣",
    "6": "6️⃣",
    "7": "7️⃣",
    "8": "8️⃣",
    "9": "9️⃣"
})


@client.event
async def on_ready():
    await tree.sync()
    print(f"Bot online: {client.user}")


@tree.command(
    name="reactemoji",
    description="Add alphabet reactions to an existing message"
)
@app_commands.describe(
    message_id="ID of the existing message",
    text="Text to convert into letter reactions"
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
                "Could not find this channel.",
                ephemeral=True
            )
            return

        # Fetch the existing message
        message = await channel.fetch_message(msg_id)

        # Add reactions for each character in order
        added = 0
        skipped = []

        for char in text.lower():
            emoji = emoji_map.get(char)

            if emoji is None:
                skipped.append(char)
                continue

            try:
                await message.add_reaction(emoji)
                added += 1

            except discord.HTTPException:
                # Continue if Discord rejects a reaction
                skipped.append(char)

        result = f"Finished! Processed {added} reactions."

        if skipped:
            result += "\nSome characters were skipped or could not be added."

        await interaction.followup.send(
            result,
            ephemeral=True
        )

    except ValueError:
        await interaction.followup.send(
            "Please enter a valid message ID.",
            ephemeral=True
        )

    except discord.NotFound:
        await interaction.followup.send(
            "Message not found. Check the message ID.",
            ephemeral=True
        )

    except discord.Forbidden:
        await interaction.followup.send(
            "I need View Channel, Read Message History, and Add Reactions permissions.",
            ephemeral=True
        )

    except discord.HTTPException:
        await interaction.followup.send(
            "Discord could not complete the reaction request.",
            ephemeral=True
        )

@tree.command(
    name="sendtext",
    description="Send text directly into the channel"
)
@app_commands.describe(
    text="The message you want the bot to send"
)
async def sendtext(
    interaction: discord.Interaction,
    text: str
):
    if len(text) > 2000:
        await interaction.response.send_message(
            "Your text is too long. Discord allows up to 2000 characters.",
            ephemeral=True
        )
        return

    await interaction.response.send_message(
        "Message sent!",
        ephemeral=True
    )

    await interaction.channel.send(
        text,
        allowed_mentions=discord.AllowedMentions.none()
    )


client.run(TOKEN)
