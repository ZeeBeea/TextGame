import doctest



class Room:
    description = ''
    interactableItems  = {}
    name = ''
    def __init__(self, name: str, description: str, interactableItems: dict):
        self.name = name
        self.description = description
        self.interactableItems = interactableItems
    def interact(self, item):
        return item

class Item:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
teaTeacup = Item("Unflavored Tea", "Tea in a chipped teacup. It's a wonder the tea hasn't spilled everywhere")
teacup = Item("Teacup", "An empty teacup. It's very chipped, but the pattern around the rim must have been fancy at some point")
tea = Item("Tea", "A box of tea. It's mostly used, and smells more like dust than tea")
sugar = Item("Sugar", "It's a bag of sugar! It's mostly empty, only a few spoonfuls left")
milk = Item("Milk", "A bottle of milk. It's half-full, and smells fine? Let's use it anyway")
waterKettle = Item("Kettle with Water", "It's the red kettle, with water in it. Is it heavy?")
kettle = Item("Kettle", "A rust red kettle. I mean it's painted red, not that it's rusty")
matches = Item("Matches", "A small book of matches. All of the first row is used")




class Stove:
    name = "Stove"
    description = "A gas stove."
    xtraDesc = "It doesn't have a pilot light. We need a match or lighter"
    lit = False
    kettleOn = False
    tea = False
    def __init__(self):
        pass
    def updateDesc(self):
        
        if self.lit:
            self.xtraDesc = "The burners are burning. I hope the gas bill isn't too high"
        if self.kettleOn:
            self.xtraDesc = "The kettle is boiling on the stove. If we want to add something, now's the time"
        if self.tea:
            self.xtraDesc = "Theres tea boiling on the stove."
        
        self.description = "A gas stove" + self.xtraDesc


    

class Kitchen(Room):
    description = "A dingy kitchen. Theres a gas stove in the corner. Theres a cuboard as well."


    cuboard = Room(
        name="Kitchen Cuboards",
        description="The cupboards are reletivly bare. Theres a kettle and tea. Oh, in the corner theres a book of matches",
        interactableItems= {"tea" : tea, "kettle": kettle, "matches": matches}
    )

    interactableItems = {"stove": Stove(), "cuboard": cuboard}
    name = "Kitchen"

    


    def interact(self, item: str) -> Item:
        match item:
            case "Matches":
                self.lit = True
                return None
            case "Kettle with Water":
                if self.lit:
                    self.kettleOn = True
                    return None
                else: 
                    print("The stove isn't lit yet")
                    return kettle
            case "Tea":
                if self.kettleOn:
                    self.tea = True
                    return None
                else: 
                    print("Theres no where to put the tea")
                    return tea
            case "Teacup": 
                if self.tea: 
                    return teaTeacup
                else: 
                    print("Putting the teacup on a stove isn't how you boil water")
                    return None
                
                    
