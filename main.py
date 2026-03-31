import doctest
import time
import roomClasses


previousRooms = []
inventory = []
currentRoom = None
state = "run"
commands = ["Look around", "Help",]


def mainLoop():
    userIn = input('\033[32;5m_ \033[0m').lower()
    match userIn:
        case "l" | "look around":
            print(currentRoom.name)
            print(currentRoom.description)
            mainLoop()
        case "help" | "h":
            list_commands() 
            print()
        case "inventory" | "i":
            list_inventory(inventory)
            print()
        case "back" | "b":
            move_back()
        case "use" | "u":
            use()
            
        case _: 
            interact(userIn)
def ready():
    global currentRoom
    currentRoom = roomClasses.Kitchen
    run_intro()
    print("type |Look around| (or |L|)to look describe the room or place you're looking at.\n Type the name of an object to interact with it. ")

def run_intro():
    timer = 0
    print("Hello") 
    time.sleep(timer)
    print("Do you remember how we got here?")
    time.sleep(timer)
    print("No. I don't either")
    time.sleep(timer)
    print("You can't see anything?")
    time.sleep(timer)
    print("I don't think I can interact with anything")
    time.sleep(timer)
    print("Look, how does this sound? Tell me where to look, and I'll describe it to you. You can get the both of us out")
    time.sleep(timer)
    print()

def use():
    global currentRoom
    global inventory
    inItem = input("What do you want to use?").lower()
    tool = None
    for items in inventory:
        if items.name.lower() == inItem:
            tool = items
    if tool == None:
        pass
    else: 
        inventory[inventory.index(tool)] = currentRoom.interact(tool.name)
        inventory.remove(None)
        # ITS FINE
    mainLoop()


def interact(item: str):
    global currentRoom
    global previousRooms
    if item in currentRoom.interactableItems.keys() and currentRoom.interactableItems[item].__class__.__name__ == "Item":
        if currentRoom.interactableItems[item] != None:
            add_to_inv(currentRoom.interactableItems[item])
            currentRoom.interactableItems[item] = None
    elif item in currentRoom.interactableItems.keys():
        previousRooms.append(currentRoom)  
        currentRoom = currentRoom.interactableItems[item]
        print(currentRoom.name)
        print(currentRoom.description) 
    mainLoop()
  
def move_back():
    global currentRoom
    if len(previousRooms) > 0:
        currentRoom = previousRooms[len(previousRooms)- 1]
        previousRooms.remove(previousRooms[len(previousRooms)- 1])
    mainLoop()
            
def list_commands():
    for a in commands:
        print(a, end = ',')
    mainLoop()
        
def list_inventory(inv):
    for x in inv:
        print(x.name, end = ' ')
    mainLoop()

def add_to_inv(item):
    inventory.append(item)
    print("Added " + item.name + ' to inv')
    mainLoop()



ready()
mainLoop()

