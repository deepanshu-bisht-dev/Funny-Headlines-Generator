import random

subjects = [
    "Narendra Modi",
    "Droupadi Murmu",
    "Sundar Pichai",
    "Satya Nadella",
    "Mukesh Ambani",
    "Gautam Adani",
    "Anand Mahindra",
    "N.R. Narayana Murthy",
    "Kiran Mazumdar-Shaw",
    "Amitabh Bachchan",
    "Shah Rukh Khan",
    "Priyanka Chopra",
    "A.R. Rahman",
    "Sachin Tendulkar",
    "Virat Kohli",
    "MS Dhoni",
    "PV Sindhu",
    "Mary Kom",
    "Nirmala Sitharaman",
    "Amartya Sen"
]

actions = [
    "launches",
    "fights",
    "marries",
    "kidnaps",
    "challenges",
    "cooks for",
    "trolls",
    "hugs",
    "teaches",
    "spies on",
    "rescues",
    "annoys",
    "interviews",
    "roasts",
    "high-fives",
    "ghosts",
    "chases",
    "tricks",
    "impresses",
    "copies",
    "follows",
    "ignores",
    "surprises"

]

places_or_things = [
    "at McDonald's",
    "on Mars",
    "in the bathroom",
    "at a wedding",
    "on a rickshaw",
    "in Parliament",
    "at the gym",
    "on Instagram",
    "in a jungle",
    "at midnight",
    "on a cricket pitch",
    "in a traffic jam",
    "at a railway station",
    "on the moon",
    "in a classroom",
    "at a five-star hotel",
    "on a treadmill",
    "in a haunted house",
    "at a chai stall",
    "on live TV",
    "in space",
    "at a wedding sangeet",
    "on a Mumbai local train"

]

while True :
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    sentence = f" Headline : {subject} {action} {place_or_thing}."
    print("\n"+sentence)

    user_input = input("Do you want another sentence? (yes/no)").strip().lower()
    if user_input == "no":
        break

print("\nThanks for using funny headlines generator. Have a fun day!")
