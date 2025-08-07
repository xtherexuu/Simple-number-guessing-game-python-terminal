from range import defineRange
from drawing import drawNumber


def startGame(settingsObj):
    start_number = settingsObj["start_number"]
    end_number = settingsObj["end_number"]
    auto_restart = settingsObj["auto_restart"]
    start = True
    while start:
        print("")
        print("---------------------------------------")
        print("Guess the number!")
        guessed_number = int(input("Type here: "))

        while guessed_number < start_number or guessed_number > end_number:
            print(
                "Your number is not included in your numbers range, please guess again."
            )
            guessed_number = int(input("Type here: "))

        # Tutaj losujemy liczbe

        lucky_number = drawNumber(start_number, end_number)

        # Porownujemy wynik
        if lucky_number == guessed_number:
            print("Congratulations! You've guessed the number!")
            print(str(lucky_number) + " is your lucky number!")
            if auto_restart:
                continue
            else:
                break
        else:
            print("Unfortunately, you haven't guessed.")
            print(
                "Your number: "
                + str(guessed_number)
                + " Random number was: "
                + str(lucky_number)
            )
            if auto_restart:
                continue
            else:
                break
