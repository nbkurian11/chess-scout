import json, requests, sys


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
url = f"https://api.chess.com/pub/player/{username}/games/2026/12"
print(url)

response = requests.get(url, headers={"User-Agent": "scout"})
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