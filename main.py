from game import startGame
from settings import loadSettings, saveSettings, manageSettings

print("-----------------------------------------------")
print("Hi, welcome in Number Guessing Game")
print("-----------------------------------------------")
print("")

[status, res] = loadSettings()
if status == 4:
    print(res)
    print("Enter [C] - if you want to create the file now.")
    print("Enter [S] - if you want to define settings later and start the game.")
    print("Enter [E] - if you want to exit the game.")
    decission = input("Type here: ")
    while (
        decission.upper() != "C"
        and decission.upper() != "S"
        and decission.upper() != "E"
    ):
        print("You can type only 'C', 'S' or 'E', try again.")
        print("Enter [C] - if you want to create the file now.")
        print("Enter [S] - if you want to define settings later and start the game.")
        print("Enter [E] - if you want to exit the game.")
        decission = input("Type here: ")
    if decission.upper() == "E":
        exit()
    elif decission.upper() == "C":
        settingsObj = manageSettings("save")
        startGame(settingsObj)
    else:
        settingsObj = manageSettings("nosave")
        startGame(settingsObj)

if status == 3 or status == 2:
    print("Something is wrong with your settings file - " + res)
    print("Enter [C] - if you want to correct the file now.")
    print("Enter [S] - if you want to define settings later and start the game.")
    print("Enter [E] - if you want to exit the game.")
    decission = input("Type here: ")
    while (
        decission.upper() != "C"
        and decission.upper() != "S"
        and decission.upper() != "E"
    ):
        print("You can type only 'C', 'S' or 'E', try again.")
        print("Enter [C] - if you want to correct the file now.")
        print("Enter [S] - if you want to define settings later and start the game.")
        print("Enter [E] - if you want to exit the game.")
        decission = input("Type here: ")
    if decission.upper() == "E":
        exit()
    elif decission.upper() == "C":
        settingsObj = manageSettings("save")
        startGame(settingsObj)
    else:
        settingsObj = manageSettings("nosave")
        startGame(settingsObj)

else:
    print("-----------------------------------------------")
    print("Game detected that you have complete settings file.")
    print("Start-range number: " + str(res["start_number"]))
    print("End-range number: " + str(res["end_number"]))
    print("Auto restart: " + str(res["auto_restart"]))
    print("-----------------------------------------------")
    print("Enter [S] - if you want to load the settings, and start game now.")
    print("Enter [C] - if you want to change your settings file.")
    print(
        "Enter [O] - if you want to omit the settings, pick them later, and start the game now."
    )
    print("Enter [E] - if you want to exit the game.")
    decission = input("Type here: ")
    while (
        decission.upper() != "S"
        and decission.upper() != "C"
        and decission.upper() != "O"
        and decission.upper() != "E"
    ):
        print("You can type only 'S', 'C', 'O' or 'E', try again.")
        print("Enter [S] - if you want to load the settings, and start game now.")
        print("Enter [C] - if you want to change your settings file and play.")
        print(
            "Enter [O] - if you want to omit the settings, pick them later, and start the game now."
        )
        print("Enter [E] - if you want to exit the game.")
        decission = input("Type here: ")
    if decission.upper() == "E":
        exit()
    elif decission.upper() == "C":
        settingsObj = manageSettings("save")
        startGame(settingsObj)
    elif decission.upper() == "O":
        settingsObj = manageSettings("nosave")
        startGame(settingsObj)
    else:
        settingsObj = manageSettings("load")
        startGame(settingsObj)
