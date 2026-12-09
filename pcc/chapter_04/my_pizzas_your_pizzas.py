pizzas = ["diavola", "pepperoni", "margarita"]

friend_pizzas = pizzas[:]

pizzas.append("hawaiian")
friend_pizzas.append("boneless")

print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("My friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(pizza)
