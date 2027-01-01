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

    if result == "resigned" or result == "checkmated" or result == "timeout":
        return "loss"
    else:
        return "draw"

   


print(get_result(game, "bob"))