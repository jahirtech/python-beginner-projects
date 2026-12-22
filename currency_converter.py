
# ===============================
# create currency rate list
# =============================
exchange_rates = {
    "BDT": 1.0,
    "USD": 124.70,
    "GBP": 159.04,
    "EUR": 133.01,
    "INR": 1.354,
    "JPY": 0.7687,
    "AUD": 79.65,
    "CAD": 86.10,
    "SGD": 95.60,
    "CNH": 18.56,
    "LKR": 2.67,
    "SAR": 33.34,
    "AED": 34.04,
    "KWD": 402.08,
    "QAR": 34.35,
    "OMR": 325.17,
    "MYR": 29.91,
    "PKR": 0.4525,
    "CHF": 143.33
}

# ============================
# Display Currency Rates
# ============================
def display_currencies():
    for key , value in exchange_rates.items():
        print(f"{key} : {value}")
        
# ==============================
# 2. Take amount from the user
# ===============================
def get_user_amount():
    amount = float(input("Enter your amount : "))
    return amount

# ============================
# 3. Take user source currency
# ===========================
def get_user_source_currency():
    source_currency = input("Enter your source currency nane : ")
    return source_currency

# ===============================
# 4. Take user target_currency
# ==============================
def get_user_target_currency():
    target_currency = input("Enter your target currency name : ")
    return target_currency

# ============================
# 5. Currency Converter
# ===========================

def convert_currency(amount, source , target):
    result = (amount/exchange_rates[source]) * exchange_rates[target]
    print(f"Converted Currency : {result:2f}")
       
# =============================
# 6.  Main Function
# ========================
def main():
    amount = get_user_amount()
    source = get_user_source_currency()
    target = get_user_target_currency()
    convert_currency(amount , source, target)
    

# Runt the Aplication
if __name__ == "__main__":
    main()
