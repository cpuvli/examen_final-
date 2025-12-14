#----------------------------------------------------------
# IMPORTS
#----------------------------------------------------------
import json   # jason import
import random     
from colorama import init    #colorama import
init()    #inzialization of colorama

RESET = "\033[0m"     # all colorama colors
GREEN = "\033[0m"
RED = "\033[91m"
YELLOW = "\033[93m"
GRAY = "\033[90m"
WHITE = "\033[97m"

#----------------------------------------------------------
# LOAD DATA
#----------------------------------------------------------
archivo = "ingredients.json"

f = open(archivo,"r")   # opening json file to read it
datos = json.load(f)    # loading json
f.close()

recipes = datos["Recipes"]  # list of recipes 
wrong_ingredients = datos["WrongIngredients"]
hall_of_fame = datos["HallOfFame"]

#----------------------------------------------------------
# CLASSES
#----------------------------------------------------------
class Character:
    def __init__(self,name,symbol,position): # constructor 
        self.name=name
        self.symbol=symbol
        self.position=position
    def __str__(self):
        return f"I am {self.name} at position {self.position}"

class Chef(Character): # class chef
    def __init__(self,name,symbol,position,special_power):
        self.name=name
        self.symbol=symbol
        self.position=position
        self.special_power=special_power
        self.score=0  # poins of the chef
        self.collected_ingredients=[] #empty list of the ingredients
        self.used_bonus=False

class BoardCharacter(Character):
    def __init__(self,name,symbol,role,position): #constructor
        self.name=name
        self.symbol=symbol
        self.role=role
        self.position=position

#----------------------------------------------------------
# CREATE CHARACTERS
#----------------------------------------------------------
gordon=Chef("Gordon Ramsay","G",(1,1),"Strategic Shout")
massimo=Chef("Massimo Bottura","M",(1,2),"Quality Bonus")
chefs=[gordon,massimo]  #list of the chefs

mouse1=BoardCharacter("Mouse1","X","mouse",(3,3))
mouse2=BoardCharacter("Mouse2","X","mouse",(4,5))
mouse3=BoardCharacter("Mouse3","X","mouse",(5,2))
all_mice=[mouse1,mouse2,mouse3] #list of all mice

#----------------------------------------------------------
# BOARD FUNCTIONS
#----------------------------------------------------------
def creating_board_initial(): # create the initial game board
    lab=[ [1,1,1,1,1,1,1,1],
          [1,0,0,0,0,0,0,1],
          [1,0,0,0,0,0,0,1],
          [1,0,0,0,0,0,0,1],
          [1,0,0,0,0,0,0,1],
          [1,0,0,0,0,0,0,1],
          [1,0,0,0,0,0,0,1],
          [1,1,1,1,1,1,1,1]
        ]
    return lab

def imprimir_board(lab): # this part is for printing the board with colors
    for i in range(len(lab)):
        line="" 
        for j in range(len(lab[0])):
            e=lab[i][j]  # for each elemt of the board 
            if e==1:   # for the wallss
                line+=f"{WHITE}1 {RESET}"
            elif e==0: # for the empty space
                line+=f"{GRAY}0 {RESET}"
            elif e in ["G","M"]:  # for the chefs
                line+=f"{YELLOW}{e} {RESET}"
            elif e=="X":  # for the mice
                line+=f"{RED}X {RESET}"
        print(line)
    print() 

def update_board():  # update the board with character positions
    lab=creating_board_initial()
    for c in chefs:
        row,col=c.position
        lab[row][col]=c.symbol #with rows and columns, we put the symbols
    for m in all_mice:
        row,col=m.position
        lab[row][col]=m.symbol
    imprimir_board(lab) # print the updated board

#----------------------------------------------------------
# MOVEMENTS
#----------------------------------------------------------
movs={"w":(-1,0),"s":(1,0),"a":(0,-1),"d":(0,1)}  # dictionary of the movements
moves_per_turn=3  # moves allower per each turn
total_steps=0  # total steps counter

#----------------------------------------------------------
# HELPER FUNCTIONS
#----------------------------------------------------------
def element_in_list(element,lst):  # this helps us to see if an elemnt is in a list
    for e in lst:
        if e==element:
            return True
    return False

def counting_correct_ingredients(chef,recipe): # to count how many correct ingredients
    required=recipe["ingredients"]
    count=0 # counter
    for ing in required:
        if element_in_list(ing,chef.collected_ingredients):
            count+=1
    return count

def counting_points(recipe): # calculating points for the recipe
    print(f"Recipe completed: {recipe['name']} ----------------")
    for chef in chefs:
        corrects=counting_correct_ingredients(chef,recipe)
        points=corrects*2
        chef.score+=points
        print(f"{chef.name}: {corrects} correct ingredients => {points} points. TOTAL: {chef.score}")

def next_recipe(index): # to see what happens when we change the recipe
    for chef in chefs: # for all the chefs..
        chef.collected_ingredients=[] # reset the list of the ingredients collected
        chef.used_bonus=False # let use the bonus again
    if index<len(recipes): #check if we have recipes
        print(f"NEXT RECIPE: {recipes[index]['name']}")
        return recipes[index]
    return None

#----------------------------------------------------------
# MINIGAME 
#----------------------------------------------------------
def minigame(chef,recipe):  # this minigame is to gain ingredients
    a=random.randint(1,20)  # random number betewen 1 and 20 
    b=random.randint(1,20)
    ans=input(f"{chef.name}, what is {a}+{b}? ") #ask the chef the sum
    try:
        num=int(ans) # to check the answer is a int
    except:
        num=-1 # I force the answer to be wrong
    
    if num==a+b:
        i=0
        while i<len(recipe["ingredients"]):
            ing = recipe["ingredients"][i]  # to iterate on the ingredients 
            if element_in_list(ing, chef.collected_ingredients)==False: # if the chef doesn't have the ingredient
                chef.collected_ingredients.append(ing) # he gains it
                print(f"{chef.name} gained {ing}")
                i = len(recipe["ingredients"]) # to stop the loop 
            else:
                i += 1 # to check all the ingredients of the list
    else:
        rand_index=random.randint(0,len(wrong_ingredients)-1) # pick a random wrong ingredient
        chef.collected_ingredients.append(wrong_ingredients[rand_index])
        print(f"{chef.name} received wrong ingredient: {wrong_ingredients[rand_index]}")

#----------------------------------------------------------
# MOVE BOARD CHARACTERS
#----------------------------------------------------------
def move_board_characters():  # to move the mice randomly
    for bc in all_mice:
        possible=[]   # possible move
        for di,dj in movs.values():  # check all the movement directions
            ni,nj=bc.position[0]+di,bc.position[1]+dj # calculate the new position
            if 0<=ni<8 and 0<=nj<8:  # staying on the board
                lab_tmp=creating_board_initial() # create the new board
                if lab_tmp[ni][nj]==0:  # if the space is empty
                    possible.append((ni,nj)) # add to possible moves
        if len(possible)>0:
            bc.position=possible[random.randint(0,len(possible)-1)] #moves the mouse in a random possible place

#----------------------------------------------------------
# SUPERPOWERS
#----------------------------------------------------------
def superpower_gordon(chef): 
    if chef.used_bonus==False:
        chef.used_bonus=True
        print(f"{chef.name} uses {chef.special_power}: will not lose ingredient to mouse once!")

def superpower_massimo(chef):
    if chef.used_bonus==False:
        chef.used_bonus=True
        chef.score+=2
        print(f"{chef.name} uses {chef.special_power}: starts with +2 points!")

#----------------------------------------------------------
# MAIN GAME LOOP
#----------------------------------------------------------
current_index=0  # current recipe index
current_recipe=recipes[current_index]   # current recipe
game_running=True    # to control the game loop

while game_running:
    for chef in chefs:  
        print(f"Turn of chef: {chef.name}") 
        print(chef)  # show chef info
        update_board()   # show the board
        print(f"Collected ingredients: {chef.collected_ingredients}")
        print(f"Score: {chef.score}")
        print(f"Current recipe: {current_recipe['name']} requires: {current_recipe['ingredients']}")

        moves_done=0    # reset moves done
        while moves_done<moves_per_turn:
            mv=input("Move (w/a/s/d): ")  # ask for moves
            try:
                di,dj=movs[mv]
                ni,nj=chef.position[0]+di,chef.position[1]+dj  # new position
                if 0<=ni<8 and 0<=nj<8:  # check we are on the board
                    collision=False 
                    for other in chefs: # check collision with other chef
                        if other!=chef and other.position==(ni,nj):
                            collision=True # collision true 
                    if collision==False:
                        lab_tmp=creating_board_initial()
                        if lab_tmp[ni][nj]==0:
                            chef.position=(ni,nj)
                            total_steps+=1
                            moves_done+=1
                            if total_steps%3==0:
                                move_board_characters()
                            update_board()
                        else:
                            print("Can't move there! Wall.")
                    else:
                        print("Can't move there! Another chef is there.")
                else:
                    print("Can't move there!")
            except KeyError:
                print("Invalid input! Use w/a/s/d")

        minigame(chef,current_recipe)

        for mouse in all_mice:
            if chef.position==mouse.position and len(chef.collected_ingredients)>0: # if they are in the same place and the chef has at least one ingredient
                if chef.name=="Gordon Ramsay" and chef.used_bonus==False:
                    superpower_gordon(chef)  # gordon uses his superpower
                else:  
                    ing_remove=chef.collected_ingredients[0] # this is the first element of the list "collected"
                    new_list=[] #this is a new list
                    for i in chef.collected_ingredients: # we see all the ingredients of the list
                        if i!=ing_remove: # sìif i is different form the first element (that we have to steal)
                            new_list.append(i) # we put it in the new list
                    chef.collected_ingredients=new_list # now we update the chef list
                    print(f"A mouse stole one ingredient from {chef.name}")

        if chef.name=="Massimo Bottura" and chef.used_bonus==False:
            superpower_massimo(chef)

    recipe_done=False  #to check if the recipe is completed
    for chef in chefs:
        correct=counting_correct_ingredients(chef,current_recipe) # we count how many correct ingredients
        if correct==len(current_recipe["ingredients"]): #if they have all the correct ingredients
            recipe_done=True # the recipe is completed
    if recipe_done:
        counting_points(current_recipe) # we count the points
        current_index+=1 # we update the index
        new_recipe=next_recipe(current_index) # we use the function to go to the other recipe

        if new_recipe != None: # if we have other recipes available
         current_recipe = new_recipe # we continue to the next recipe
        else:
            game_running=False # if not, we end the game

#----------------------------------------------------------
# WINNER
#----------------------------------------------------------
winner = chefs[0]  # we assume that the first chef is the winner

for chef in chefs: # we check on all the chefs 
    if chef.score > winner.score: # if the score is higher, he becames the winner
        winner = chef

print(f"GAME OVER!")
print(f"The winner is {winner.name} with {winner.score} points!")

f = open(archivo,"w") # we open "archivo" to write
hall_of_fame.append(winner.name) # we add the winner name
json.dump(datos,f) # we save the changes
f.close()

print(f"Hall of Fame: {hall_of_fame}") # show the hall of fame

