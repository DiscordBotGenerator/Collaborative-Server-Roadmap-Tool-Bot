import discord
from discord.ext import commands

class Roadmap(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.roadmap_items = {}

    @commands.command(name='add_roadmap_item', help='Adds a new item to the server roadmap.')
    async def add_roadmap_item(self, ctx, *, item_description):
        """Adds a new item to the server roadmap."""
        guild_id = ctx.guild.id
        if guild_id not in self.roadmap_items:
            self.roadmap_items[guild_id] = []

        item_id = len(self.roadmap_items[guild_id]) + 1
        self.roadmap_items[guild_id].append({
            'id': item_id,
            'description': item_description,
            'votes': 0,
            'status': 'Proposed'
        })

        await ctx.send(f'Roadmap item added: ID - {item_id}, Description - {item_description}')

    @commands.command(name='list_roadmap', help='Lists all items on the server roadmap.')
    async def list_roadmap(self, ctx):
        """Lists all items on the server roadmap."""
        guild_id = ctx.guild.id
        if guild_id not in self.roadmap_items or not self.roadmap_items[guild_id]:
            await ctx.send('The server roadmap is currently empty.')
            return

        embed = discord.Embed(title=f'{ctx.guild.name} Server Roadmap', color=0x00FF00)
        for item in self.roadmap_items[guild_id]:
            embed.add_field(name=f'ID: {item["id"]} - {item["status"]}', value=item['description'] + f' (Votes: {item["votes"]})', inline=False)

        await ctx.send(embed=embed)



async def setup(bot):
    await bot.add_cog(Roadmap(bot))
