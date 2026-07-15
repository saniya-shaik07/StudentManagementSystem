# ==============================
# Login Function
# ==============================

# Import Database Connection and Cursor
from database import cursor


# ==============================
# Function to Login
# ==============================
def login():

    print("\n" + "=" * 30)
    print("            LOGIN")
    print("=" * 30)

    # Get Username and Password
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    # SQL Query
    query = """
    SELECT *
    FROM users
    WHERE username = %s
    AND password = %s
    """

    # Execute Query
    cursor.execute(query, (username, password))

    # Fetch User
    user = cursor.fetchone()

    # Check Login
    if user:
        print("\n✅ Login Successful!")
        return True

    print("\n❌ Invalid Username or Password.")
    return False

