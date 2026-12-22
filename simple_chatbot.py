
import datetime

# =======================================================
# 1. create dictionaries to store user question and answer
# ========================================================
responses = {
    "hello": "Hello! How are you?",
    "hi": "Hi! Nice to meet you.",
    "how are you": "I am fine. Thank you!",
    "what is your name": "I am Python Chatbot."
}

# =========================
# 2. User Greating Function
# =========================
def get_user():
    return "Welcome to Our Chatboat !"
    
# ============================
# 3. User Input
# =============================
def get_user_input():
    user = input("User : ").strip().lower()
    return user

# ================================
# 4. Get Responses From Chatbot
# ===============================
def get_response(answer):
    if answer in responses:
        return responses[answer]
    
# =================================
# 5. Show Help to Display Command
# ================================
def show_help():
    pass

# =========================
# 5. Get Current Time
# ========================
def get_current_time():
    current_time = datetime.datetime.now()
    return current_time.strftime("%I:%M %p")
    
# ===================================
# 6. Get Current Date
# ===================================
def get_current_date():
    current_date =datetime.datetime.now()
    return current_date.strftime("%d-%m-%Y")


# ===================================
# 7. Control the Chatbot
# ==================================
def chatbot():
    print(get_user())
    user = get_user_input()
    answer = get_response(user)
    print("Chatbot : " , answer)
    print("Current Time : " , get_current_time())
    print("Current Date : " , get_current_date())
   

# Run the Application   
if __name__ == "__main__":
    chatbot()
    