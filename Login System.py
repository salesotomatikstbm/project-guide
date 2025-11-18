# Login System
def login_system():
    # Simple user database
    users = {
        'admin': 'admin123',
        'student': 'python123',
        'user1': 'password1'
    }
    
    print("=== LOGIN SYSTEM ===")
    
    while True:
        print("\n1. Login")
        print("2. Register")
        print("3. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            # Login process
            username = input("Enter username: ")
            password = input("Enter password: ")
            
            if username in users and users[username] == password:
                print(f"Login successful! Welcome {username}")
                
                # Simple menu after login
                while True:
                    print("\n--- Main Menu ---")
                    print("1. View Profile")
                    print("2. Change Password")
                    print("3. Logout")
                    
                    user_choice = input("Enter choice: ")
                    
                    if user_choice == '1':
                        print(f"Username: {username}")
                    elif user_choice == '2':
                        new_password = input("Enter new password: ")
                        users[username] = new_password
                        print("Password changed successfully!")
                    elif user_choice == '3':
                        print("Logged out successfully!")
                        break
                    else:
                        print("Invalid choice!")
            else:
                print("Invalid username or password!")
                
        elif choice == '2':
            # Registration process
            new_username = input("Enter new username: ")
            
            if new_username in users:
                print("Username already exists!")
            else:
                new_password = input("Enter password: ")
                confirm_password = input("Confirm password: ")
                
                if new_password == confirm_password:
                    users[new_username] = new_password
                    print("Registration successful!")
                else:
                    print("Passwords do not match!")
                    
        elif choice == '3':
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice! Please try again.")

# Run the login system
login_system()