guests = ['anthony bourdain', 'zweig', 'mom']

print(f'To Mr {guests[0].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'To Mr {guests[1].capitalize()},\nHope this letter finds you in a nice place, full of love and with the certainty that Europe is doing well.')
print(f'Dear {guests[-1]}, would you like to come with me to this amazing dinner I have?\n')

print(f"Heard {guests[1].capitalize()} can't make it to the dinner\n")
guests[-2] = 'elon musk'

print(f'To Mr {guests[0].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'To Mr {guests[1].capitalize()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'Dear {guests[-1]}, would you like to come with me to this amazing dinner I have?\n')

print("Found a bigger table!\n")
# Use -4 to test the documentation about negative indexes and how slicing works
guests.insert(0, 'sarai')
# len(guest)//2 is the easiest way to ensure its the middle of the list. // to get an int
guests.insert((len(guests)//2), 'mariel') 
guests.append('josa')

print(f'To Ms {guests[0].capitalize()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'To Mr {guests[1].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'To Ms {guests[-4].capitalize()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'To Mr {guests[3].title()},\nPlease receive my invitation to dinner with us at Chateau Ledau.')
print(f'Dear {guests[4].capitalize()}, would you like to come with me to this amazing dinner I have?')
print(f'Dear {guests[5].capitalize()}, would you like to come with me to this amazing dinner I have?\n')

print("Sorry guys, it happens that I can only invite 2 people\n")

print(f'Im so sorry {guests.pop(0).capitalize()} you cannot come to dinner')
print(f'Im so sorry {guests.pop(0).title()} you cannot come to dinner')
print(f'Im so sorry {guests.pop().capitalize()} you cannot come to dinner')
print(f'Im so sorry {guests.pop()} you cannot come to dinner\n')

print(f'{guests[0].capitalize()} you are still invited to dinner')
print(f'{guests[1].title()} you are still invited to dinner\n')


del guests[1]
del guests[0]
print(f'List: {guests}')







