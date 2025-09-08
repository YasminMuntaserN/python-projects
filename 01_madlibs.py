name = input("What is your name? ")
skills = []

flag = 'y'
while flag == 'yes' or flag == 'y':
    skill = input("Enter your skill: ")
    skills.append(skill.strip().capitalize())
    flag = input("Do you have more skills? (yes/no): ").lower().strip()

print(f"\nHello {name}, you have amazing skills like {', '.join(skills)}. Keep learning !")
