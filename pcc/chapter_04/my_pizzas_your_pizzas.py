pizzas = ["diavola", "pepperoni", "margarita"]

friend_pizzas = pizzas[:]

pizzas.append("hawaian")
friend_pizzas.append("boneless")

for x in pizzas:
    print(f"My favorite pizzas are: {x}")

for y in friend_pizzas:
    print(f"My friend's favorite pizzas are: {y}")
