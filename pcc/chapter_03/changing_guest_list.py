guests = ["anthony bourdain", "zweig", "mom"]

print(
    f"To Mr {guests[0].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau."
)
print(
    f"To Mr {guests[1].capitalize()},\nHope this letter finds you in a nice place, full of love and with the certainty that Europe is doing well."
)
print(
    f"Dear {guests[-1]}, would you like to come with me to this amazing dinner I have?\n"
)

print(f"Heard {guests[1].capitalize()} can't make it to the dinner\n")
guests[-2] = "elon musk"

print(
    f"To Mr {guests[0].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau."
)
print(
    f"To Mr {guests[1].title()},\nHope this letter finds you in a nice place, full of love and with the certainty that Europe is doing well."
)
print(
    f"Dear {guests[-1]}, would you like to come with me to this amazing dinner I have?"
)
