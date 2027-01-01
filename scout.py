import json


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

   

with open("games.json", encoding="utf-8") as f:
    data = json.load(f)

games = data["games"]
print(len(games))


wins = 0
losses = 0
draws = 0

for g in games:
    result = get_result(g, "youngneezybreezy")
    if result == "win":
        wins = wins + 1
    elif result == "loss":
        losses += 1
    else:
        draws += 1
    

   

print(wins, losses, draws)