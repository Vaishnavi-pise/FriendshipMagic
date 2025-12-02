import random


strong_bond_quotes = [
    "Strong friendships do not break easily.",
    "A strong bond stays strong even in silence.",
    "True friends stay connected no matter the distance.",
    "Real friendship survives every test.",
    "Strong bonds are created by trust and honesty."
]

normal_bond_quotes = [
    "Friendship adds beauty to life.",
    "Good friends bring joy to ordinary days.",
    "Friends make life brighter.",
    "Friendship is one of the best gifts of life.",
    "Every friend brings something new to your life."
]

new_bond_quotes = [
    "Every friendship begins with a simple hello.",
    "New friends bring new energy to life.",
    "New friendships create new memories.",
    "A new friend can change your life.",
    "New friendships often become lifelong bonds."
]

missing_bond_quotes = [
    "True friends are never apart; they stay in the heart.",
    "Missing you reminds me how important you are.",
    "Distance can't weaken real friendship.",
    "I miss the moments we laughed together.",
    "Friends may be far, but memories stay close."
]

classmate_quotes = [
    "Classmates become great friends through shared memories.",
    "A classmate today, a friend forever.",
    "The best friendships start in the classroom.",
    "Classmates share the funniest and craziest moments.",
    "School days are special because of classmates like you."
]

just_friend_quotes = [
    "Friends make life brighter and better.",
    "A simple friend can bring big happiness.",
    "Just a friend, but still very special.",
    "Friendship means sharing smiles and moments.",
    "Life is easier with friends around."
]

stickers = ["🔥", "💛", "✨", "😎", "🌟", "💫", "❤️", "🎯", "🤝", "😊"]

def add_emoji(quote):
    num = random.randint(1, 2)
    return quote + " " + "".join(random.choices(stickers, k=num))

print("🎉 Friendship Bonding ❤🎉")

while True:
    print("\nChoose an option:")
    print("1. Enter Friend's Name")
    print("2. Exit")

    choice = input("Enter your choice (1 or 2): ")

    if choice == "2":
        print("Thank you! 😊")
        break
    elif choice == "1":
        name = input("Enter your friend's name: ")
        bond = input("Enter bond type (strong / normal / new / missing / classmate / just friend): ").lower()

        if bond == "strong":
            quote = random.choice(strong_bond_quotes)
        elif bond == "normal":
            quote = random.choice(normal_bond_quotes)
        elif bond == "new":
            quote = random.choice(new_bond_quotes)
        elif bond == "missing":
            quote = random.choice(missing_bond_quotes)
        elif bond == "classmate":
            quote = random.choice(classmate_quotes)
        elif bond == "just friend":
            quote = random.choice(just_friend_quotes)
        else:
            print("Unknown bond type! Try again.")
            continue

        quote_final = add_emoji(quote)

        print(f"\n💛 Quote for {name}:")
        print(f"👉 {quote_final}")
    else:
        print("Invalid choice! Please enter 1 or 2.")
