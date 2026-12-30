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
   

print(find_colour(game, "sam99"))