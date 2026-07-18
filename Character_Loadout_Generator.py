from enum import Enum
import random

#Enum Classes
class Weapon(Enum):
    DAGGER =  1
    SWORD = 2
    AXE = 3
    BOW = 4
    STAFF = 5

class Armor(Enum):
    CLOTH = 1
    LEATHER = 2
    CHAIN = 3
    PLATE = 4

class Modifier(Enum):
    CRITCHANCE = 1
    ATTACKSPEED = 2
    LIFESTEAL = 3
    POISON = 4
    FIRE = 5
    ICE = 6
    LIGHTNING = 7
    DEFENSEBOOST = 8
    HEALTHBOOST = 9

#character loadout class
class characterLoadOut:
    
#constructor & overloaded operator methods
    def __init__(self, weapon = Weapon.DAGGER, armor = Armor.CLOTH, modifiers = []):
        self.__weapon = weapon
        self.__armor = armor
        self.__modifiers = modifiers

    def __str__(self):
        modString = ""
        for mod in self.getModifiers():
            modString += f"\t\t{mod.name}\n"

        if len(self.getModifiers()) == 0:
            return (
                f"Loadout:\n"
                f"\tWeapon:\t{self.getWeapon().name}\n"
                f"\tArmor:\t{self.getArmor().name}\n"
                f"\tModifiers:\n"
                f"\t\tNone"
            )
        else:
            return (
                f"Loadout:\n"
                f"\tWeapon:\t{self.getWeapon().name}\n"
                f"\tArmor:\t{self.getArmor().name}\n"
                f"\tModifiers:\n"
                f"{modString}"
            )
    def __eq__(self,other):
        if not isinstance(other, characterLoadOut):
            return False
        return self.getWeapon() == other.getWeapon() and self.getArmor() == other.getArmor() and len(self.getModifiers()) == len(other.getModifiers())

    def __lt__(self, other):
        if not isinstance(other, characterLoadOut):
            return False
        return self.ranking() < other.ranking()

    def ranking(self):
        return (len(self.getModifiers()), self.getWeapon().value, self.getArmor().value)

#Getters and Setters    
    def getWeapon(self):
        return self.__weapon

    
    def setWeapon(self, value):
        self.__weapon = value

    
    def getArmor(self):
        return self.__armor

    
    def setArmor(self, armorValue):
        self.__armor = armorValue

    
    def getModifiers(self):
        return self.__modifiers

    
    def setModifiers(self, modifierValues):
        self.__modifiers = modifierValues
        
#add item methods        
def addWeapon(weapon):
    if weapon.upper() not in Weapon.__members__:
        while weapon.upper() not in Weapon.__members__:
            print("Incorrect Entry. Try Again")
            displayWeaponMenu()
            weapon = input("Enter Desired Weapon: ")
    return Weapon[weapon.upper()]

def addArmor(armor):
    if armor.upper() not in Armor.__members__:
        while armor.upper() not in Armor.__members__:
            print("Incorrect Entry. Try Again")
            displayArmorMenu()
            armor = input("Enter Desired Weapon: ")
    return Armor[armor.upper()]
          
def addModifier(modifier,currentMods):
    while (modifier.upper() not in Modifier.__members__ or Modifier[modifier.upper()] in currentMods):
        print("Invalid or already selected Entry. Try Again")
        displayModifierMenu(currentMods)
        modifier = input("Enter Desired Modifier: ")
    return Modifier[modifier.upper()]

#Loadout Generation Methods

#User created custom Loadout
def customLoadOut(obj):
    modifiers = []
    choice = ""

    displayWeaponMenu()
    weaponChoice = input("Enter Desired Weapon: ")
    weaponChoice = addWeapon(weaponChoice)
    
    displayArmorMenu()
    armorChoice = input("Enter Desired Armor: ")
    armorChoice = addArmor(armorChoice)

    while choice.lower() != "n":
        choice = input("Would you like to add (more) modfiers? Y/N: ")
        if choice.lower() == "y":
            displayModifierMenu(modifiers)
            modChoice = input("Enter Desired Modifier: ")
            modifiers.append(addModifier(modChoice,modifiers))
        elif len(modifiers) < 1:
            print("No modfiers added")        

    obj.setWeapon(weaponChoice)
    obj.setArmor(armorChoice)
    obj.setModifiers(modifiers)
    
    return obj        

#auto generated custom loadouts
def autoCustomLoadOut(obj):
    modifiers = []
    choice = 1

    weaponChoice = Weapon(random.randint(1,5))
    
    armorChoice = Armor(random.randint(1,4))

    while choice != 0 and len(modifiers) < 9:
        modChoice = Modifier(random.randint(1,9))
        if modChoice in modifiers:
            while modChoice in modifiers:
                modChoice = Modifier(random.randint(1,9))
        modifiers.append(modChoice)
        choice = random.randint(0,1)

        obj.setWeapon(weaponChoice)
        obj.setArmor(armorChoice)
        obj.setModifiers(modifiers)
        
    return obj

#sorting Method for loadouts
def sortKey(objectList):
    sortedLoadouts = sorted(objectList, key=lambda loadout: (len(loadout.getModifiers()),loadout.getWeapon().value,loadout.getArmor().value), reverse=True)

    return sortedLoadouts

#comparison logic
def compare(objectList):
    checkPairNum = random.randint(5,len(objectList))
    
    for i in range(checkPairNum):
        firstRandNum = random.randint(0,(len(objectList) - 1))
        secondRandNum = random.randint(0,(len(objectList) - 1))

        if firstRandNum == secondRandNum:
            while firstRandNum == secondRandNum:
                firstRandNum = random.randint(0,(len(objectList) - 1))
                secondRandNum = random.randint(0,(len(objectList) - 1))
              
        print(f"{i + 1}) Loadouts Compared:")
        print(f"{objectList[firstRandNum]}")
        print(f"{objectList[secondRandNum]}\n")

        if objectList[firstRandNum] == objectList[secondRandNum]:
            print("Loadouts are Equal\n")
        elif objectList[firstRandNum] < objectList[secondRandNum]:
            print(f"Loadout 2 is greater\n")
        else:
            print(f"Loadout 1 is greater\n")

#Menu Methods
def displayMainMenu(gameloadouts):
    if len(gameloadouts) == 0:
        print("---Welcome to Character Loadout Creator---\n")
        print("Enter 1 to start loadout creation")
        print("Enter 2 to exit program\n")
    else:
        print("\n---Character Loadout Creator---\n")
        print("Enter 1 to add custom character loadout to existing loadouts")
        print("Enter 2 to add default character loadout to existing loadouts")
        print("Enter 3 to compare character loadouts")
        print("Enter 4 to exit program and print saved loadouts\n")

def displayWeaponMenu():
    print("Choose a weapon: ")
    for w in Weapon:
        print(w.name)

def displayArmorMenu():
    print("Choose armor: ")
    for a in Armor:
        print(a.name)

def displayModifierMenu(currentMods):
    print("Available Modifiers: ")
    for mod in Modifier:
        if mod not in currentMods:
            print(mod.name)
    
def main():
    gameloadouts = []
    acceptableChoices = [1,2,3,4]
    numloadouts = random.randint(6,10)
    randAuto = random.randint(1,(numloadouts - 1))

    while True:
        if len(gameloadouts) == 0:
            displayMainMenu(gameloadouts)
            choice = int(input("Enter Choice: "))
            if choice != 1 and choice != 2:
                while choice != 1 and choice != 2:
                    print("Invalid Entry. Only enter numbers 1 or 2")
                    choice = int(input("Enter Choice: "))
            if choice == 1:
                for i in range(numloadouts):
                    gameloadouts.append(characterLoadOut())
                for j in range(randAuto):
                    gameloadouts[j] = autoCustomLoadOut(gameloadouts[j])
                print(f"{randAuto} auto generated custom loadouts added to the collection")
                print(f"{len(gameloadouts) - randAuto} default loadouts added to the collection")
                print("The current loadouts are the following: \n")

                for a in range(numloadouts):
                    print(gameloadouts[a])
            else:
                break

        else:
            displayMainMenu(gameloadouts)
            choice = int(input("Enter Choice: "))
            if choice not in acceptableChoices:
                while choice not in acceptableChoices:
                    print("Invalid Entry. Only enter numbers 1-4")
                    displayMainMenu()
                    choice = int(input("Enter Choice: "))
                    
            if choice == 1:
                gameloadouts.append(characterLoadOut())
                gameloadouts[-1] = customLoadOut(gameloadouts[-1])
                print("\nCustom loadout sucessfully added to collection!\n")
            elif choice == 2:
                gameloadouts.append(characterLoadOut())

                print("\nDefault loadout sucessfully added to collection!\n")
                
            elif choice == 3:
                compare(gameloadouts)     
            elif choice == 4:
                sortedLoadouts = sortKey(gameloadouts)
                for loadout in sortedLoadouts:
                    print(loadout)
                    
                break
            

main()
