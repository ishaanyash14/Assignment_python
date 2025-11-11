import requests

def fetch_users():
    try:
        res = requests.get("https://jsonplaceholder.typicode.com/users")
        res.raise_for_status()
        users = res.json()

        if not users:
            print("No users found.")
            return

        for i, u in enumerate(users, 1):
            print(f"User {i}:")
            print(f"  Name: {u['name']}")
            print(f"  Username: {u['username']}")
            print(f"  Email: {u['email']}")
            print(f"  City: {u['address']['city']}")
            print("-" * 25)

    except requests.exceptions.RequestException as e:
        print("Error:", e)

if __name__ == "__main__":
    fetch_users()
