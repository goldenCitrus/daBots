""""""
import os
import json
import random
import discord
from pathlib import Path

NON_RATIO_CHANNEL = {"vent-advice-channel"}
BASE_DIR = Path(__file__).resolve().parent

def ratio(info):
    """Random chance to rely with ratio to a message"""
    filename = f'{info.message.guild.name}.json'
    filepath = f'Information Files\\{filename}'

    #User Info
    user_id = str(info.message.author.id)
    user_name = info.message.author.name.capitalize()

    #Condtions
    num = random.randint(0,75)
    send_ratio = num == 30
    print(num)
    shiny_message = random.randint(0,4080) == 4000
    is_user_bot = user_id != str(info.botid)
    valid_channel = info.message.channel.name not in NON_RATIO_CHANNEL

    # Load leaderboard
    if os.path.exists(filepath):
        with open(filepath, encoding="utf-8") as f:
            board = json.load(f)
    else:
        board = {}

    if info.message.author == info.client.user:
        return

    # Ratio trigger
    if send_ratio and is_user_bot and valid_channel:
        info.return_message = f"{info.message.author.mention} Ratio"

        if user_id in board:
            board[user_id]["ratio"] += 1
        else:
            board[user_id] = {
                "name": user_name,
                "ratio": 1,
                "points": 0,
                "penalty": 0,
                "player": 0
            }

        game_members_file = BASE_DIR / "Information Files" / "client.txt"
        with open(game_members_file, encoding="utf-8") as f:
            game_members = [line.strip('\n') for line in f.readlines()]

        print(user_name)
        print(game_members)
        if board[user_id]['player']:
            board[user_id]["points"] += 1

        # Sort leaderboard
        board = dict(sorted(
            board.items(),
            key=lambda x: x[1]["ratio"],
            reverse=True
        ))

        with open(filepath, mode="w", encoding="utf-8") as f:
            json.dump(board, f, indent=4)

        return

    elif shiny_message and is_user_bot and valid_channel:
        info.return_message = f"{info.message.author.mention} I actually kinda like this one"

def leaderboard(info):
    """Display's a leaderboard of ratioed users"""
    server_name = info.message.guild.name
    json_file = BASE_DIR / "Information Files" / f"{server_name}.json"

    if os.path.exists(json_file):
        with open(json_file, encoding="utf-8") as f:
            board = json.load(f)
    else:
        board = {}

    embed = discord.Embed(
        title=f'Leaderboard for {server_name}',
        description='Top 10 most ratioed users'
    )

    embed.set_thumbnail(url=info.message.guild.icon)

    if not board:
        info.return_message = 'No one in this server has been ratioed yet :pensive:'
        return
    for i, (_, data) in enumerate(board.items()):
        if i >= 10:
            break

        embed.add_field(
            name=f"{i+1}. {data['name']}",
            value=f"Ratioed {data['ratio']} times",
            inline=False
        )

    info.return_message = embed
