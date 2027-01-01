import json, requests, sys

from datetime import date


game = {
    "white": {"username": "Mike", "result": "win"},
    "black": {"username": "Sam99", "result": "resigned"},
}

def find_colour(game, username):
   if  game["white"]["username"].lower() == username.lower():
      return "white"
   if  game["black"]["username"].lower() == username.lower():
         return "black"

   return ""



def get_result(game, username):
    colour = find_colour(game, username)

    if colour == "":
        return "not found";

    result = game[colour]["result"]


    if result == "win":
        return "win"

    if result == "resigned" or result == "checkmated" or result == "timeout" or result == "abandoned":
        return "loss"
    else:
        return "draw"

   

username = sys.argv[1]

today = date.today()

year = today.year
month = today.month - 1

if month == 0:
    month = 12
    year = year - 1


url = f"https://api.chess.com/pub/player/{username}/games/{year}/{month:02d}"
print(url)

try:
    response = requests.get(url, headers={"User-Agent": "scout"})
except requests.exceptions.RequestException:
    print(f"Couldn't get games for {username}. Check the spelling and your internet.")
    sys.exit()

if response.status_code != 200:
    print(f"Chess.com didn't return games for {username} (code {response.status_code}).")
    sys.exit()


data = response.json()

games = data["games"]


wins = 0
losses = 0
draws = 0

for g in games:
    result = get_result(g, username)
    if result == "win":
        wins = wins + 1
    elif result == "loss":
        losses += 1
    else:
        draws += 1
    

   

total = len(games)

print(f"{username} played {total} games last month")
print(f"Wins: {wins}")
print(f"Losses: {losses}")
print(f"Draws: {draws}")

if total > 0:
    win_rate = wins / total * 100
    print(f"Win rate: {win_rate:.0f}%")