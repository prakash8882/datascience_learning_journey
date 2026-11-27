#Treasure Island Project

print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
choice1 = input('You are at a cross road. Where do you want to go? Type "left" or "right".').lower()

if choice1 == "left":
    choice2 = input('You have come to a lake.'
                    ' There is an island in the middle of the lake.'
                    'Type "wait" to wait and type "swim" to swim.').lower()
    if choice2 == "wait":
        choice3 = input('You arrived at the island.'
                        'There is a house with three doors.'
                        'one red, one blue, and one yellow.'
                        'Which colour do you choose?')
        if choice3 == "red":
            print("Its full of fire. Game over.")
        elif choice3 == "yellow":
            print("You find the treasure. You win.")
        else:
            print("You entered in a room full of beasts. Game over.")
    else:
        print("You get attacked bt angry trout.Game over")

else :
    print("You fell into a hole. Game over! ")

