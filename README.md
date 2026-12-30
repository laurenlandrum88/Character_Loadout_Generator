
# PROJECT TITLE:
Character Loadout Generator

---

## PROJECT DESCRIPTION:
The Character Loadout Generator is an object-oriented Python application that simulates the creation and ranking of custom RPG-style character loadouts. Each loadout consists of a weapon, armor, and a collection of modifiers that affect the overall effectiveness of the build.

The project was created to strengthen object-oriented programming skills while demonstrating the use of custom classes, enumerations, and sorting algorithms. Instead of simply generating random equipment, the program also evaluates complete loadouts and ranks them according to configurable comparison rules using operator overloading.

---

## DATE:
6/25/2026

---

## AUTHORS:
Lauren Landrum

---

## FEATURES:
* Menu based navigation
* Auto populate RPG-style character load-outs
* Customize character load-outs by choosing one weapon, one armor type, and non-repeatable modifiers
* Compare random character load-outs to determine which load-out is stronger based on predefined weapon strength, armor strength, and number of modifiers
* Print a sorted list of existing character load-outs by overall strength and effectiveness

---

## TECHNOLOGIES USED:
* Programming Language: Python
* Development Tools: PyCharm

---

## SCREENSHOTS:
<img width="1198" height="1044" alt="Start_of_Program" src="https://github.com/user-attachments/assets/416b0773-8dbf-4d6b-a0d2-45f16a6a3ed9" />
<img width="1198" height="1050" alt="Add_custom_Character_loadout" src="https://github.com/user-attachments/assets/7e09bcc9-a40e-494a-8092-6a13f33ca64f" />
<img width="1206" height="1040" alt="Add_Default_Loadout" src="https://github.com/user-attachments/assets/f8fe5767-7d8b-4a8d-90be-50b73afa2551" />
<img width="1196" height="1044" alt="Compare_Loadouts" src="https://github.com/user-attachments/assets/02c6bbab-0032-41a4-beb2-c3d7df3d0e68" />
<img width="1200" height="1040" alt="Print_sorted_loadouts" src="https://github.com/user-attachments/assets/e97d6e0e-411a-4fcc-9065-837f1dcd3457" />

---

## INSTALLATION:
1. Clone the Repository
1. Navigate to project directory
1. Install or configure a Python-compatible IDE such as VSCode, PyCharm, etc.
1. Open the python project file "character_loadout_generator.py" within compatible IDE
1. Once the project is open, run the character_loadout_generator.py file to begin project

---

## HOW TO USE:
1. Using prompts 1 and 2, add at least 5 or more loadouts (a mix of both custom and default is recommended)
1. Using the next section of the menu prompts to add additional automatically generated and custom loadouts
1. Once the desired number of load-outs have been entered, use either option 3 to select random load-outs of the ones created and compare them OR use option 4 to simply print the load-outs to the console and exit the program

---

## TECHNICAL CONCEPTS DEMONSTRATED:
* Object-Oriented Programming: Implemented custom classes and encapsulation methods to protect data and to create the linked list behavior to store the weapon, armor type, and number of modifiers for each respective character load-out generated as a node in the linked list
* Operator Overloading: Utilized operator overloading to create custom sorting algorithm for organizing the character load-outs based on Enum values of load-out assets and number of modifiers
* Enums: Created and iterated through enum lists to create a method that auto creates load-outs on command from the project menu

---

## CHALLENGES AND LESSONS LEARNED:
* The project was difficult at first because Python has different syntax compared to other coding languages which can make it a challenge to translate coding techniques such as operator overloading. I had to adjust my thinking and research the different errors I was encountering while implementing my sorting algorithms. Because of this project I was exposed to Enums and utilized Python-specific operator overloading to create a sorting algorithm.

---

## PLANNED FEATURES:
* Custom application user interface
* Expand loadout selections
* Design Weapon, Armor, and Modifier attribute icons for user interface
