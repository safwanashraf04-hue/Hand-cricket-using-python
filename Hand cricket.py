#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import random as rd

def hand_cricket():
    player1 = input("Enter player1 name: ")
    player2 = "Computer"
    print("Opponent name is Computer")

    player1_score = 0
    player2_score = 0
    n = int(input("Enter no. of innings in the match: "))

    for i in range(1, n + 1):
        print(f"\nInnings {i}: {player1} batting, Computer bowling")
        # Player batting
        while True:
            a = int(input("Enter numbers 1-6: "))
            if a not in range(1, 7):
                print("Invalid input. Please enter 1-6.")
                continue
            b = rd.randint(1, 6)
            print(f"Computer chooses: {b}")
            if a == b:
                print("You are out!")
                break
            player1_score += a
            print("Your score:", player1_score)

        print(f"\nComputer batting, {player1} bowling")
        input("Press Enter to continue...")
        while True:
            b = rd.randint(1, 6)
            a = int(input("Enter numbers 1-6: "))
            if a not in range(1, 7):
                print("Invalid input. Please enter 1-6.")
                continue
            print(f"Computer chooses: {b}")
            if b == a:
                print("Computer is out!")
                break
            player2_score += b
            print("Computer score:", player2_score)
            if player2_score > player1_score:
                print("Computer won this innings!")
                break

        if player1_score > player2_score:
            print(f"{player1} won this innings!")
        elif player1_score == player2_score:
            print("Innings tied.")
        else:
            print("Computer won this innings!")

    print("\n=== Final Result ===")
    print(f"{player1} total: {player1_score}")
    print(f"Computer total: {player2_score}")
    if player1_score > player2_score:
        print(f"{player1} wins the match!")
    elif player1_score == player2_score:
        print("Match tied.")
    else:
        print("Computer wins the match!")

hand_cricket()

