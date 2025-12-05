#Loop for repetition, infinite until user decides to exit
#ask the user if they want to roll a dice
#if the user enters y, roll the dice
#generate two random numbers
#print them
#if user enters n, exit the program
#else,
#enter invalid input
import random
roll_count = 0
while True:
    user_input  = input("Do you want to roll the dice? Y/N: ").strip().lower()

    if user_input == 'y':
        try:
         number_of_dices = int(input("How many dice do you want to roll? "))
         if number_of_dices <=0:
            print("Please enter a positive integer for the number of dices.")
            continue
        except ValueError:
            print("Invalid input. Please enter a valid integer for the number of dices.")
            continue
        roll_count +=1
        results = [random.randint(1,6)for _ in range(number_of_dices)]
        print("You rolled:", results)
        print("Total rolls this session:", roll_count)
        # die1 = random.randint(1,6)
        # die2 = random.randint(1,6)
        # print(f"({die1}, {die2})")
    elif user_input == 'n':
        print("Thankyou, exiting the program.")
        break
    else:
        print("Invalid input, please enter Y or N.")

# Modify the program so the user can specify how many dice they want to roll.
# Add a feature that keeps track of how many times the user has rolled the dice during the session.
# This will require a counter that increments each time the dice are rolled.