# ---------------------------------------------
# Project 3 : AI Recommendation Logic
# Name : Yatharth Jain
# ---------------------------------------------

print("=========================================")
print("      AI RECOMMENDATION SYSTEM")
print("=========================================")

print("\nChoose your favorite category:")
print("1. Movies")
print("2. Books")
print("3. Music")
print("4. Games")

choice = input("\nEnter your choice: ").lower()

# Recommendation Logic

if choice == "movies" or choice == "1":
    print("\nRecommended Movies:")
    print("- 3 Idiots")
    print("- Interstellar")
    print("- Avengers: Endgame")

elif choice == "books" or choice == "2":
    print("\nRecommended Books:")
    print("- Atomic Habits")
    print("- The Alchemist")
    print("- Rich Dad Poor Dad")

elif choice == "music" or choice == "3":
    print("\nRecommended Songs:")
    print("- Perfect - Ed Sheeran")
    print("- Believer - Imagine Dragons")
    print("- Kesariya")

elif choice == "games" or choice == "4":
    print("\nRecommended Games:")
    print("- Minecraft")
    print("- GTA V")
    print("- Valorant")

else:
    print("\nSorry! No recommendations available for your choice.")

print("\nThank you for using the AI Recommendation System!")