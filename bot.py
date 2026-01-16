import discord
from discord.ext import commands, tasks
import random

# Intents instellen zodat de bot berichten kan lezen/sturen
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Kanalen waar de bot berichten naar stuurt
CHANNEL_IDS = [
    1245960921713475626,
    1374277094330335248,
    1420924705556140154,
    1406319942701158531,
    1406319944379007167,
    1433868438027112541,
    1446478754112209026
]

# Berichten die gestuurd worden
MESSAGES = [
    "Dragon Cannelloni – 333M/s",
    "Dragon Cannelloni – 250M/s",
    "Dragon Gingerini – 2800M/s",
    "Garama and Madundung – 587.5M/s",
    "La Secret Combination – 937.5M/s",
    "Capitano Moby – 160M/s",
    "Dragon Cannelloni – 1500M/s",
    "Radioactive Ketchuru and Mustru – 1600M/s",
    "Garama and Madundung – 50M/s"
]

# Event als de bot online komt
@bot.event
async def on_ready():
    print(f"Bot is online als {bot.user}")
    auto_adv.start()  # Start automatisch berichten sturen

# Loop die elke 10 minuten berichten stuurt
@tasks.loop(seconds=600)
async def auto_adv():
    for channel_id in CHANNEL_IDS:
        channel = bot.get_channel(channel_id)
        if channel:
            message = random.choice(MESSAGES)
            await channel.send(message)

# START DE BOT HIER
bot.run("MTQ2MTEwNjIwNzQ2ODAzMjI3Mw.GqhW5p.3yQ3xZfw3ENOZv6JcjT8HABZdyGtqCc0_mxgEo")  
