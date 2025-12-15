import random
while True:
    number = random.randint(1, 100)
    choice = 0
    print("New Game Starts Now!!")
    while choice != number:
        choice = int(input("Think the number: "))
        if choice < number:
            print("Too low")
        elif choice > number:
            print("Too high")
        else:
            print("You won  Hurrah!!")
    continue_game = input("Do you want to play again? (yes/no): ").strip().lower()
    if continue_game == 'yes':
        continue
    else:
        print("Thank you for playing the game, have a nice day ")
        break
