import json


def checkSettings(settingsObj):
    correct_keys = ["start_number", "end_number", "auto_restart"]
    keys = list(settingsObj.keys())
    if correct_keys != keys:
        return [
            3,
            "Settings file has incorrect keys or extra content.",
        ]

    if (
        str(type(settingsObj["start_number"])) != "<class 'int'>"
        or settingsObj["start_number"] < 0
        or settingsObj["start_number"] > 9999
    ):
        return [2, "Invalid start number."]

    if (
        str(type(settingsObj["end_number"])) != "<class 'int'>"
        or settingsObj["end_number"] > 10000
        or settingsObj["end_number"] <= settingsObj["start_number"]
    ):
        return [2, "Invalid end number."]

    if str(type(settingsObj["auto_restart"])) != "<class 'bool'>":
        return [2, "Auto-restart value must be true or false."]

    return [1, settingsObj]


def loadSettings():
    settings = ""
    try:
        file = open("settings.json", "r")
        settings = file.read()
        file.close()
    except:
        return [4, "No settings file found."]

    try:
        settingsObj = json.loads(settings)
    except:
        return [3, "Settings file is corrupted."]

    return checkSettings(settingsObj)


def saveSettings(settingsObj):
    [code, res] = checkSettings(settingsObj)
    if code != 1:
        return [
            4,
            "Your settings are damaged. Error occured with code: "
            + str(code)
            + " and status "
            + res,
        ]
    settingsJSON = ""
    try:
        settingsJSON = json.dumps(settingsObj)
    except:
        return [
            4,
            "Error during converting settings to the JSON format, check your settings and try again.",
        ]
    try:
        file = open("settings.json", "wt")
        file.write(settingsJSON)
        file.close()
        return [1, "settings saved"]
    except:
        return [4, "Error during saving the file, please try agian."]


def generateSettings():
    print("-----------------------------------------------")
    print("Define your settings now.")
    print("-----------------------------------------------")
    print("")
    print("Pick the number with which you want to start your range.")
    print("WARNING: The number can't be lower than 0!")
    start_number = int(input("Type here: "))
    while start_number < 0:
        print("WARNING: The number can't be lower than 0!")
        start_number = int(input("Enter the start number again."))
    print("")
    print("Pick the number on which you want to end your range")
    print(
        "WARNING: The number can't be lower or equal the start number and higher than 10,000."
    )
    end_number = int(input("Type here: "))
    while end_number < start_number or end_number > 10000:
        print(
            "WARNING: The number can't be lower or equal the start number and higher than 10,000."
        )
        end_number = int(input("Enter the end number again."))
    print("")
    print("Define if you want to automaticly restart the game, after guess.")
    print("Press [Y] - if you do.")
    print("Press [N] - if you do not.")
    text_decission = input("Type here: ")
    auto_restart = False
    while text_decission.upper() != "Y" and text_decission.upper() != "N":
        print("You can pick only 'Y' or 'N'")
        text_decission = input("Try again: ")
    if text_decission.upper() == "Y":
        auto_restart = True
    else:
        auto_restart = False

    settingsObj = {
        "start_number": start_number,
        "end_number": end_number,
        "auto_restart": auto_restart,
    }

    [code, res] = checkSettings(settingsObj)
    if code != 1:
        return [
            4,
            "There was en error, during creating the settings. Please try again.",
        ]
    else:
        return [1, settingsObj]


def manageSettings(mode):
    if mode == "load":
        [code, res] = loadSettings()
        if code != 1:
            print("There was en error with code: " + str(code) + " and status " + res)
        else:
            return res
    else:
        settingsObj = {}
        [code, res] = generateSettings()
        if code != 1:
            print("There was en error with code: " + str(code) + " and status " + res)
            exit()
        else:
            settingsObj = res
        if mode == "save":
            [code, res] = saveSettings(settingsObj)
            if code != 1:
                print(
                    "There was en error with code: " + str(code) + " and status " + res
                )
            else:
                return settingsObj
        elif mode == "nosave":
            return settingsObj
        else:
            print("Error.")
            exit()
