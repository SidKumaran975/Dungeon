import random
import json
# defining variables
loot_table = ["Potion","Sword","Goblin Ear", "Shield"]
inventory = []
gold = 0
shop_items = {"Health Potion": 10, "Mana Potion": 15, "Sword": 50, "Shield": 40}
save_count = 0
#Game running function
def run_game():
    global gold
    #hp Values
    player_hp = 50
    enemy_hp = 50
    #core game loop
    while player_hp >0 and enemy_hp >0:
        try:
            player_choice = int(input(" 1 to attack or 2 to heal: "))
        except ValueError:
            print("didnt choose 1 or 2 :(")
            continue         
        #attack methodology
        if player_choice == 1:
            player_damage = random.randint(5,10)
            #crit logic
            crit_chance = random.randint(1,100)
            crit_damage= random.randinit(1,20)
            if crit_chance > 45:
                enemy_hp -= player_damage + crit_damage
            else:
                enemy_hp -= player_damage
        #Heal methodology
        elif player_choice == 2:
            heal = random.randint(5,15)
            player_hp += heal
        #Turn Skip methodology
        else:
            print("that was not an option you missed your turn:(")
        #Enemy Attack methodology
        #if statement stops a zombie enemy attack
        if enemy_hp > 0:
            enemy_damage = random.randint(5,15)
            player_hp -= enemy_damage
            player_hp = max(0,player_hp)

        print(f"your health is: {player_hp}, enemy health is: {enemy_hp}")
    #win conditions and rewards
    if player_hp > 0:
        print(f"""you won :) 
        remaining hp: {player_hp}""")
        loot = random.choice(loot_table)
        loot_gold = random.randint(10,20)# give gold
        gold += loot_gold
        print(f"You found a {loot} and {loot_gold} gold!")
        inventory.append(loot) #give loot
        print("Added to Inventory")
    #Lose conditions and penalty
    elif player_hp <= 0:
        print(f"""you lost :(
        enemy hp : {enemy_hp}""")
def run_shop():
     global gold
     print("Welcome to the store")
     print(shop_items)
     print(f"You have {gold} gold")
     # pick item from dictonary
     player_choice = input("what item would you like: ")
     player_choice = player_choice.title()
     # checks if the item exists
     if player_choice in shop_items:
        #converts item to gold value
        item_price = shop_items[player_choice]
        #brokie check
        if gold >= item_price:
         gold = gold - item_price
         #add item to inventory 
         inventory.append(player_choice)
         print(f" you have this much {gold}")
         print(f"this is in your inventory{inventory}")
        else:
         print("not enough gold brokie")
     else:
      print("item not a choice")
def save():
    global gold
    global save_count
    # what to save
    save_data = {
        "my precious gold": gold,
        "my bag of stuff": inventory,
    }
    # open/create the file. write privlages
    with open(f"dungeon_save_{save_count}.json", "w") as f:
    # save the data
        json.dump(save_data,f)
        print(f"saved game number{save_count}")
    save_count += 1
def load():
    global save_count
    global gold
    global inventory 
    try:
        #open file. Read only
        file_num = input("what number would you like to open: ")
        with open(f"dungeon_save_{file_num}.json", "r") as f:
            #variable with file data
            data = json.load(f)
            #loading variables
            gold = data["my precious gold"]
            inventory = data["my bag of stuff"]
        print(f"you have {gold} gold and {inventory} in your inventory")
        #file error exception
    except FileNotFoundError:
        print("error: maybe file doesnt exist")
while True:
    #main menu
    print(("-"*20)+"Main Menu"+("-"*20))
    pregame_check = input("""
     Check Inventory, Enter Inventory
     Check Wallet, Enter Wallet
     Enter the dungeon, Enter Play
     Exit the dungeon, Enter Exit
     Make Purchases, Enter Shop
     Save, Enter Save
     Load, Enter load
     What would you like to do: """).capitalize()
    #game logic structure
    if pregame_check == "Inventory":
        print(f"You have: {inventory}")
    #Run Function
    elif pregame_check == "Play":
        run_game()
    # enter shop
    elif pregame_check == "Shop": 
       run_shop()
    elif pregame_check == "Save":
        save()
    elif pregame_check == "Load":
        load()
    #check wallet
    elif pregame_check == "Wallet":
        print(f"You have {gold} gold")
    #exit program
    elif pregame_check == "Exit":
        print("Goodbye")
        break
    else:
        print("This isn't an option")