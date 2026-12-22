"""
 1.create a Password class by which is create single objects
 2. create PasswordManger class by which are mantained multiple objects
 3. define a main function which is controlled the program
"""
class Password:
    def __init__(self, website,user_id,password):
        self.website = website
        self.user_id = user_id
        self.password = password
        
    def to_dict(self):
        return {
            "website" : self.website,
            "user_id" : self.user_id,
            "password": self.password
        }

class PasswordManager:
    def __init__(self):
       self. passwords = []
       
    # ======================================
    #     1. Add Password
    # ===================================== 
    def add_password(self):
        website = input("Enter website : ")
        user_id = input("Enter user id : ")
        password = input("Enter password: ")
        
        pasd = Password(website,user_id,password)
        self.passwords.append(pasd.to_dict())
        print("Info Added Successfully.")
        
    # =======================================
    #     2. View All Passwords
    # ======================================
    def view_password(self):
        if not self.passwords:
            print("Password Info not available.")
        print("--------------------------------")
        for psd in self.passwords:
            print("Website : " , psd["website"])
            print("User Id : " , psd["user_id"])
            print("Password : " , psd["password"])
        print("--------------------------------")
    
    # ======================================
    #        Search Password
    # =======================================
    def search_password(self):
        if not self.passwords:
            print("Password Info not available.")
        user_id = input("Enter user id: ")
        print("-----------------------------")
        for psd in self.passwords:
            if psd["user_id"] == user_id:
                print("Searching Info is found: ")
                print("Website : " , psd["website"])
                print("User Id : " , psd["user_id"])
                print("Password : " , psd["password"])
        print("----------------------------")
    
    # ==================================
    # Update Password
    # =================================
    def update_password(self):
        if len(self.passwords) == 0:
            print("Password Info not available.")
        user_id = input("Enter your user id: ")
        for psd in self.passwords:
            if psd["user_id"] == user_id:
                print("Current Website : " , psd["website"])
                new_website = input("Enter new website or keep Current : ")
                if psd["website"]:
                    psd["website"] = new_website
                    
                print("Current Password : " , psd["password"])
                new_password = input("Enter new password or keep current Password: ")
                if psd["password"]:
                    psd["password"] =new_password
        print("Updated Successfully.")
    
    # ==================================
    # Delete Password
    # ==================================
    def delete_password(self):
        if len(self.passwords)== 0:
            print("Password Info not available.")
        user_id = input("Enter your user id : ")
        for psd in self.passwords:
            if psd["user_id"] == user_id:
                print("User id is found to delete the Info")
                confirm = input("Do you want to delete password info (yes/no):  ").lower().strip()
                if confirm =="yes":
                    self.passwords.remove(psd)
        print("Deletion Successfully.")
                

def main():
    pw = PasswordManager()
    while True:
        print("1. Add Password")
        print("2. View Password")
        print("3. Search Password")
        print("4. Udpatae Password")
        print("5. Delete Password")
        print("6. Exit")
        
        choice = input("Enter your choice : ")
        match choice:
            case "1":
                pw.add_password()
            case "2":
                pw.view_password()
            case "3":
                pw.search_password()
            case "4":
                pw.update_password()
            case "5":
                pw.delete_password()
            case "6":
                print("Thank your so much.")
                break       

if __name__ == "__main__":
    main()
   