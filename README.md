# scout (WIP)

A command line tool that helps you scout your opponent on Chess.com before you play them.

## Example

Sample output with a made-up username:

```
> python scout.py example_player
https://api.chess.com/pub/player/example_player/games/2026/12
example_player played 22 games last month
Wins: 8
Losses: 12
Draws: 2
Win rate: 36%
```

## Setup

You need Python 3.

```
pip install requests
python scout.py <chess.com username>
```

## How it works

scout gets a player's games from last month using the public Chess.com API.

Chess.com has many words for losing, like "resigned", "checkmated" and "abandoned". Instead of keeping a list of them, scout checks both players. If the opponent's result is "win", the player lost. If nobody won, it's a draw.

If the username is wrong or Chess.com is down, it prints a message and stops.

## What's next

- Win rate by color
- How they lose
- Rating trend
- Openings
- MCP server
