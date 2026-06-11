import random
import string

# Function to generate a random username
def generate_username(length):
    store = string.ascii_letters + string.digits
    username = ""
    for i in range(length):
        username += random.choice(store)
    return username

# Main function
def main():
    print("Welcome to username generator!")
    print("_" * 50)
    
    while True:  # Add this loop so menu repeats
        print("\n1. Generate username")
        print("2. Store username")
        print("3. Delete username")
        print("4. Exit")
        print("_" * 50)
        
        choice = int(input("Enter your choice (1-4): "))
        
        if choice == 1:  
            length = int(input("Enter number of characters: "))
            username = generate_username(length)
            print(f"Your username: {username}\n")
        elif choice == 2:
            store_username(username)  # Store the last generated username
        elif choice == 3:             #will be implemented in the future
            print("Coming soon...\n")
        elif choice == 4:
            print("Thanks for coming...")
            break  # No parentheses
        else:
            print("Invalid choice. Try again.\n")

def store_username(username):
    with open("username_storage.txt", "a") as file:
        content = file.write(username + "\n")
        print(f"Username '{username}' stored successfully.\n")

# Main part
if __name__ == "__main__":
    main()