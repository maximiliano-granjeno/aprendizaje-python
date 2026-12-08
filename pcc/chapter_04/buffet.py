menu = ("shrimp", "tacos", "meat balls", "fries", "sushi")

for food in menu:
    print(food)
menu[0] = "ramen"


# menu[0] = 'ramen'
#
# Traceback (most recent call last):
#   File "[path trimmed]/pcc/chapter_04/buffet.py", line 6, in <module>
#     menu[0] = 'ramen'
#     ~~~~^^^
# TypeError: 'tuple' object does not support item assignment


menu = ("ramen", "tacos", "meat balls", "fries", "pho")

for food in menu:
    print(food)
