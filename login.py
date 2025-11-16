import mysql.connector

# --- Connect to MySQL Database ---
conn = mysql.connector.connect(
    host="localhost",        # Change if your MySQL is hosted elsewhere
    user="root",             # Replace with your MySQL username
    password="123456", # Replace with your MySQL password
    database="medi"
)
cursor = conn.cursor()

# --- Signup Function ---
def signup():
    username = input("Enter a email: ").strip()
    password = input("Enter a password: ").strip()

    try:
        cursor.execute("INSERT INTO login (emailid, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        print("✅ Signup successful! You can now login.")
    except mysql.connector.IntegrityError:
        print("❌ Username already exists! Please try another.")

# --- Login Function ---
def login():
    email = input("Enter your email: ").strip()
    password = input("Enter your password: ").strip()

    cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (email, password))
    user = cursor.fetchone()

    if user:
        print(f"✅ Welcome back, {email}!")
    else:
        print("❌ Invalid email or password!")

# --- Main Program ---
def main():
    while True:
        print("\n--- MENU ---")
        print("1. Signup")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            signup()
        elif choice == "2":
            login()
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()

# --- Close connection at the end ---
cursor.close()
conn.close()
