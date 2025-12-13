# bot/main.py
import os
import discord
from discord.ext import commands #why this if import discord?
from dotenv import load_dotenv
#from services.csv_service import get_items, draw_items
from services.sheets_service import get_items, draw_items

# Load secrets from .env
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

# Intents: allow reading message content

intents = discord.Intents.default()
intents.message_content = True

# Use commands.Bot instead of Client from above
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

# Example command: !draw
# Usage: !draw [count] [category] [duplicates]
# e.g. "!draw 5 Weapon True"
@bot.command(name="draw")
async def draw(ctx, count: int = 1, category: str = None, duplicates: bool = False):
    items = get_items(category)
    drawn = draw_items(items, count, duplicates)

    if not drawn:
        await ctx.send("⚠️ No items match your filter!")
        return

    for item in drawn:
        await ctx.send(f"||{item['Card']}||")

bot.run(TOKEN)
