"""Contains the functiontaly for the Culling Games"""
import json
import os
from pathlib import Path

import discord

BASE_DIR = Path(__file__).resolve().parent

def current_rules(info):
    """Displays the current rules"""
    rules_file = BASE_DIR / "Information Files" / "Rules.txt"
    with open(rules_file, encoding="utf-8") as file:
        return_string = ''
        for num, txt in enumerate(file.readlines()):
            return_string += f'{num}. {txt}'                                 
        info.return_message = return_string

def view_points(info):
    """View the points"""
    server_name = info.message.guild.name
    json_file = BASE_DIR / "Information Files" / f"{server_name}.json"
    game_members_file = BASE_DIR / "Information Files" / "Game_Members.txt"

    with open(game_members_file, encoding="utf-8") as f:
        game_members = [line.strip('#0\n').capitalize() for line in f.readlines()]

    print(game_members)
    if os.path.exists(json_file):
        with open(json_file, encoding="utf-8") as f:
            board = json.load(f)
    else:
        board = {}
    embed = discord.Embed(
        title=f'Leaderboard for {server_name}',
        description='Users Point Vaules'
    )

    embed.set_thumbnail(url=info.message.guild.icon)

    if not board:
        info.return_message = 'No one in this server has points yet :pensive:'
        return

    board = dict(sorted(
            board.items(),
            key=lambda x: x[1]["points"],
            reverse=True
        ))
    counter = 0
    for _, (_, data) in enumerate(board.items()):
        print(data['name'])
        if data['name'] in game_members:
            counter += 1
            embed.add_field(
                name=f"{counter}. {data['name']}",
                value=f"has {data['points']} points",
                inline=False
            )

    info.return_message = embed

def add_rules(info, rule):
    """Add a rule to the culling games"""
    server_name = info.message.guild.name
    json_file = BASE_DIR / "Information Files" / f"{server_name}.json"

    if os.path.exists(json_file):
        with open(json_file, encoding="utf-8") as f:
            user_info = json.load(f)
    else:
        user_info = {}

    if user_info[str(info.message.user.id)]["points"] >= 5:
        embed = discord.Embed(
        title='Rule was added to the Game',
        description=f'{rule}'
    )
        user_info[str(info.message.user.id)]["points"] -= 5
        embed.set_thumbnail(url=info.message.guild.icon)

        rules_file = BASE_DIR / "Information Files" / "Rules.txt"
        with open(rules_file, encoding="utf-8") as file:
            file.write(f'{rule}\n')

        info.return_message = embed

        with open(json_file, encoding="utf-8") as f:
            json.dump(user_info, f, indent=4)
    else:
        embed = discord.Embed(
        title='Rule was not added to the Game',
        description='You dont have the points needed'
        )

        info.return_message = embed
    return

def join_the_game(info):
    """Allows users to join the game"""
    json_file = BASE_DIR / "Information Files" / f"{info.message.guild.name}.json"

    user_id = str(info.message.user.id)
    user_name = info.message.user.name

    if os.path.exists(json_file):
        with open(json_file, encoding="utf-8") as f:
            board = json.load(f)
    else:
        board = {}

    if not user_id in board:
        board[user_id] = {
            "name": user_name,
            "ratio": 0,
            "points": 0,
            "penalty": 0,
            "player": 1
        }
    elif user_id in board and board[user_id]["player"] == 0:
        board[user_id]["player"] = 1
        info.return_message = 'was added to the Game'
    else:
        info.return_message = "you can't join twice"
