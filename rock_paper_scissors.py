# ========================================
# 1.get choice from rock, paper, scissors
# ========================================
def get_choices():
    choices = ['rock', 'paper', 'scissors']
    return choices
# =========================================
# 2. generate random choice for computer
# =========================================
def generate_computer_choice(choices):
    import random
    return random.choice(choices)
# ==================================
# 3. User choices
# ==================================
def get_user_choices():
    user_choice = input("Enter rock , paper , scissors : ")
    return user_choice

# =============================================
# 4. Play the game and win and lose calculation
# ==============================================
def winer_lose_calculate(user_choice , computer_choice):
    draw_score = 0
    user_score = 0
    computer_score = 0
    
    if user_choice == computer_choice:
        draw_score +=1
        print("draw !")
    elif user_choice =="rock" and computer_choice =="scissors":
        user_score +=1
        print("Your Win !")
        
    elif user_choice == "paper" and computer_choice == "rock":
        user_score +=1
        print("You Win !")
        
    elif user_score == "scissors" and computer_choice == "paper":
        user_score +=1
        print("You Win !")
        
    else:
        computer_score += 1
        print("Computer Lose")
        
    print(f"Draw Score : {draw_score}")
    print(f"Winner Score : {user_score}")
    print(f"Loser Score : {computer_score}")
    
    
# ==================================
# Main Function to controll the game
# ==================================

def main():
    while True:
     choices = get_choices()
     user_choice = get_user_choices()
     computer_choice = generate_computer_choice(choices)
     winer_lose_calculate(user_choice,computer_choice)
     
     choice = input("Do you want to any more play the game(yes/no):  ").strip().lower()
     
     if choice !="yes":
         print("Thank You to play the Game!")
         break

# run the game
if __name__ == "__main__":
    main()
