import secrets
import string

# ==========================================
# 1. Function to get password length from user
# ==========================================
def get_password_length():
    while True:
        try:
            length = int(input("Enter the desired password length (minimum 8 characters): "))
            if length < 8:
                print("Password length must be at least 8 characters. Please try again.")
            elif length > 128:
                print("Password length must not exceed 128 characters. Please try again.")  
            else:
                return length
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
            
            
# ==========================================
# 2. Function to generate a random password
# ==========================================
def generate_password(length):
    # Define the character sets to choose from
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_characters = string.punctuation
    
    # combine all character sets into one
    all_characters = lowercase + uppercase + digits + special_characters

    # Ensure the password contains at least one character from each category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(special_characters)
    ]

    # Fill the rest of the password length with random choices from all categories
    
    for _ in range(length - 4):
        password.append(secrets.choice(all_characters))

    # Shuffle the password list to ensure randomness and convert it to a string
    secrets.SystemRandom().shuffle(password)
    return ''.join(password)

# ==========================================
# 3. Function to display the generated password
# ==========================================

def display_password(password):
    print(f"Generated password: {password}")
    print("Password length: ", len(password))



# =======================
# 4. Main Function
# =======================
def main():
    while True:
        length = get_password_length()
        password = generate_password(length)
        display_password(password)
        
        # generate another password or exit
        choice = input("Do you want to generate another password? (y/n): ").strip().lower()
        if choice != 'y':
            print("Exiting the password generator. Goodbye!")
            break

if __name__ == "__main__":
    main()