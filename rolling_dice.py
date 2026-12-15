
# ==============================================================
# create a roll_history list to store the results of each roll
# =============================================================
roll_history = []

# ==============================================================
# 1. define a function to dice_roll() 
# ==============================================================
def dice_roll():
    import random
    # roll a six-sided die
    roll = random.randint(1, 6)
    # store the result in roll_history
    # roll_history.append(roll)
    return roll

# ==============================================================
# 2. define a function to display the result of the roll
# ==============================================================

def display_result(result):
    print(f"You rolled a {result}")
    
# ==============================================================
# 3. define a function to display the roll history
# ==============================================================
def display_roll_history():
    print("Roll History:")
    for index, roll in enumerate(roll_history, start=1):
        print(f"Roll {index}: {roll}")
        
        
# ==============================================================
# 4. define a function to roll the dice multiple times
# ==============================================================

def count_result():
    for number in range(1, 7):
        count = roll_history.count(number)
        print(f"Number {number} was rolled {count} times.")
        
        
# ==============================================================
# 5. calculate the statistics of the rolls
# ==============================================================
def calculate_statistics():
    total_rolls = len(roll_history)
    if total_rolls == 0:
        print("No rolls to calculate statistics.")
        return
    
    
    total_rolls = len(roll_history)
    total_sum = sum(roll_history)
    average_roll = total_sum / total_rolls
    highest_roll = max(roll_history)
    lowest_roll = min(roll_history)
    
    print(f"Total Rolls: {total_rolls}")
    print(f"Average Roll: {average_roll:.2f}")  
    print(f"Highest Roll: {highest_roll}")
    print(f"Lowest Roll: {lowest_roll}")
    
    
def play_game():
    while True:
        print("\nWelcome to the Dice Rolling Game!")
        print("Press 'r' to roll the dice.")
        print("Press 'h' to view roll history.")
        print("Press 's' to view statistics.")
        print("Press 'c' to count results.")
        print("Press 'q' to quit the game.")
        
        user_input = input("Enter your choice: ").lower()
        
        
        if user_input == 'r':
            result = dice_roll()
            roll_history.append(result)
            display_result(result)
            
        elif user_input == 'h':
            display_roll_history()
            
        elif user_input == 's':
            calculate_statistics()
            
        elif user_input == 'c':
            count_result()
            
        elif user_input == 'q':
            print("Thanks for playing!")
            break
        
        else:
            print("Invalid input. Please try again.")
            
            
if __name__ == "__main__":
    play_game()
