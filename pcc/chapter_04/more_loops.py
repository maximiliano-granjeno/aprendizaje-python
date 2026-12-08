my_foods = ["pizza", "falafel", "carrot cake"]
friend_foods = my_foods[:]

my_foods.append("cannoli")
friend_foods.append("ice cream")

for x in my_foods:
    print(f"My favorite foods are: {x}")

for y in friend_foods:
    print(f"My friends favorite foods are: {y}")
