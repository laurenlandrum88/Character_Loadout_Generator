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
    
#constructor
    def __init__(self, weapon = Weapon.DAGGER, armor = Armor.CLOTH, modifiers = []):
        self.weapon = weapon
        self.armor = armor
        self.modifiers = modifiers

    def __str__(self):
        modString = ""
        for mod in self.modifiers:
            modString += f"\t\t{mod.name}\n"

        if len(self.modifiers) == 0:
            return (
                f"Loadout:\n"
                f"\tWeapon:\t{self.weapon.name}\n"
                f"\tArmor:\t{self.armor.name}\n"
                f"\tModifiers:\n"
                f"\t\tNone"
            )
        else:
            return (
                f"Loadout:\n"
                f"\tWeapon:\t{self.weapon.name}\n"
                f"\tArmor:\t{self.armor.name}\n"
                f"\tModifiers:\n"
                f"{modString}"
            )
    def __eq__(self,other):
        if not isinstance(other, characterLoadOut):
            return False
        return self.weapon == other.weapon and self.armor == other.armor and len(self.modifiers) == len(other.modifiers)

    def __lt__(self, other):
        if not isinstance(other, characterLoadOut):
            return False
        return self.ranking() < other.ranking()

    def ranking(self):
        return (len(self.modifiers), self.weapon.value, self.armor.value)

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

#Menu Functions
def displayMainMenu():
    print("---Welcome to Character Loadout Creator---\n")
    print("Enter 1 to create custom character loadout")
    print("Enter 2 to create default character loadout")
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

#Loadout Generation Methods

#User created custom Loadout
def customLoadOut():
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
    
    return weaponChoice, armorChoice, modifiers

#auto generated custom loadouts
def autoCustomLoadOut():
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
    
    return weaponChoice, armorChoice, modifiers


#sorting function for loadouts
def sortKey(objectList):
    sortedLoadouts = sorted(objectList, key=lambda loadout: (len(loadout.modifiers),loadout.weapon.value,loadout.armor.value), reverse=True)

    return sortedLoadouts

#comparison logic
def compare(objectList):
    checkPairNum = random.randint(1,len(objectList))
    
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

#Main Program function
def main():
    gameloadouts = []
    acceptableChoices = [1,2,3,4]
       
    while True:
        displayMainMenu()
        choice = int(input("Enter Choice: "))
        if choice not in acceptableChoices:
            while choice not in acceptableChoices:
                print("Invalid Entry. Only enter numbers 1-4")
                displayMainMenu()
                choice = int(input("Enter Choice: "))
                
        #auto/custom loadout choice       
        if choice == 1:
            customChoice = int(input("Enter 1 for Auto Generated Loadouts and 2 for Custom: "))
            
            if customChoice != 1 and customChoice != 2:
                while customChoice != 1 and customChoice != 2:
                    print("Invalid Entry. Enter only 1 or 2!")
                    customChoice = int(input("Enter 1 for Auto Generated Loadouts and 2 for Custom: "))
                    
            if customChoice == 1:
                numLoadOuts = int(input("Enter number of desired auto generated character loadouts: "))
                
                for i in range(numLoadOuts):
                    weapon, armor, modifiers = autoCustomLoadOut()
                    gameloadouts.append(characterLoadOut(weapon, armor, modifiers))
                print(f"{numLoadOuts} auto generated loadouts added to collection!\n")

            else:
                numLoadOuts = int(input("Enter number of desired custom character loadouts: "))
                
                for i in range(numLoadOuts):
                    weapon, armor, modifiers = customLoadOut()
                    gameloadouts.append(characterLoadOut(weapon, armor, modifiers))
                print(f"{numLoadOuts} custom loadouts added to collection!\n")

        #Choice to generate default loadouts
        elif choice == 2:
            numLoadOuts = int(input("Enter number of desired default character loadouts: "))

            for j in range(numLoadOuts):
                gameloadouts.append(characterLoadOut())

            print(f"{numLoadOuts} default loadouts added to collection!\n")

        #choice to compare loadouts (will only execute if there are two or more loadouts)    
        elif choice == 3:
            if len(gameloadouts) == 0 or len(gameloadouts) < 2:
                print("Zero loadouts to compare or loadouts less than 2. Enter Another Choice!")
                continue
            else:
                compare(gameloadouts)

        #choice to sort and print available loadouts
        elif choice == 4:
            sortedLoadouts = sortKey(gameloadouts)
            for loadout in sortedLoadouts:
                print(loadout)
                
            break
    
        
#Running main function
main()

        
        
    
    
