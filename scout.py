import json, requests, sys

from datetime import date


#The functions purpose is to find out what colour a user is in the game of chess
#the username is inputted by the user on the terminal
def find_colour(game, username):
   if  game["white"]["username"].lower() == username.lower():
      return "white"
   if  game["black"]["username"].lower() == username.lower():
         return "black"

   return ""  #player is not in the game


#the purpose of this function is to find out who the result (win or loss or draw) of a match
#if the colour was not found that means player was not in the game, and based on the result found the function returns the outcome
def get_result(game, username):
    colour = find_colour(game, username)

    if colour == "":
        return "not found"

    result = game[colour]["result"]


    if colour == "white":
        opponent = "black"
    else:
        opponent = "white"

    if result == "win":
        return "win"

    if game[opponent]["result"] == "win":
        return "loss"
    else:
        return "draw"

   

if len(sys.argv) <= 1:
    print("Please enter a Chess.com username.")
    print("Usage: python scout.py <chess.com username>")
    sys.exit()

username = sys.argv[1]


today = date.today()

year = today.year
month = today.month - 1

#we are checking last months stats, month can equal 0 if its january, During January we check December's results
#so we make month equal to 12
if month == 0:
    month = 12
    year = year - 1

#url holds the value of the exact page you need from chess.com
url = f"https://api.chess.com/pub/player/{username}/games/{year}/{month:02d}"
print(url)


# the request itself can fail (no internet, too many redirects), so stop instead of crashing

try:
    response = requests.get(url, headers={"User-Agent": "scout"})
except requests.exceptions.RequestException:
    print(f"Couldn't get games for {username}. Check the spelling and your internet.")
    sys.exit()
# chess.com answered, but anything except 200 means we didn't get games,
# so print the error code and stop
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