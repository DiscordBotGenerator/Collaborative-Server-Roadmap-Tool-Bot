import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import asyncio

# Load environment variables from .env file
load_dotenv()
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Check if the cogs directory exists, and create it if it doesn't
cogs_dir = './cogs'
if not os.path.exists(cogs_dir):
    os.makedirs(cogs_dir)
    print(f'Created cogs directory: {cogs_dir}')

# Bot setup
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Load cogs
async def load_cogs():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py'):
            try:
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f'Loaded cog: cogs.{filename[:-3]}')
            except Exception as e:
                print(f'Failed to load cog cogs.{filename[:-3]}. Error: {e}')


@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} ({bot.user.id})')
    await load_cogs()
    print('Bot is ready!')


async def main():
    try:
        await bot.start(DISCORD_TOKEN)
    except discord.LoginFailure:
        print("Improper token has been passed.")


if __name__ == '__main__':
    asyncio.run(main())
