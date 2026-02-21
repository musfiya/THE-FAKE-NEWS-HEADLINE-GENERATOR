import random
import time
subjects=[
    "grandma",
    "sleepy cat",
    "angry pigeon",
    "my math teacher",
    "alien tourist",
    "invisible man",
    "confused robot",
    "retired superhero",
    "ninja toddler"

]
actions=[
    "steals snacks from",
    "declares war on",
    "starts dance battle",
    "tries to marry",
    "starts crying in",
    "teaches yoga to ",
    "gets banned from",
    "files a complaint at",
    "orders pizza at"
]
places=[
    "the moon",
    "a school bus",
    "a wedding ceremony",
    "the parliament",
    "a space station",
    "a fast food kitchen",
    "the reality show",
    "a classroom",
    "an airport security line"
    
]
print("*"*70)
print("         THIS IS YOUR  FAKE HEADLINE GENERATOR        ")
print("*"*70)
time.sleep(3)
while True:
    print("enter custom words for this headline ( or press enter to skip)")
    user_subject=input("enter a subject(press enter to skip):").strip()
    user_actions=input("enter an action(or press enter to skip)").strip()
    user_places=input("enter a place(or press enter to skip)").strip()
    if user_subject:
        if user_subject not in subjects:
            subjects.append(user_subject)
    elif user_actions:
        if user_actions  not in actions:
            actions.append(user_actions)
    elif user_places:
        if user_places  not in places:
            places.append(user_places)
    s= user_subject if user_subject else random.choice(subjects)
    a= user_actions if user_actions else random.choice(actions)
    p=user_places if user_places else random.choice(places)
    print("="*70)
    print(f"breaking news: {s} {a} {p}")
    print("="*70)

    if user_subject:
        subjects.remove(user_subject)
        user_subject=""
    elif user_actions:
        actions.remove(user_actions)
        user_actions=""
    elif user_places:
        places.remove(user_places)
        user_places=""
    again =input("genrate another headline? (y/n)").lower().strip()
    if again!="y":
        print("goodbye")
        break

