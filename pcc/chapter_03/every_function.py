things_i_like = [
    "read",
    "math",
    "programming",
    "running",
    "japanese stationery",
    "physical books",
    "Stefan Zweig",
]

til_sorted = sorted(things_i_like, reverse=True)
print(f"I'm gonna start by sorting all the things i like {til_sorted}\n")

til_sorted.sort(reverse=True)
print(
    f"Oops, i remember the sorted built-in function doesn't do it right, let's do it again {til_sorted}\n"
)

things_i_like.sort()
print(
    f"Oops, i failed again. Thankfully I saved a copy. Now i'm going to do it right with the original {things_i_like}"
)
print("Now we are talking...")

print(f"I'm not so good at {things_i_like.pop()}. I'm gonna take it out")
print(
    f"Hmm... actually I like all kinds of stationery not just the {things_i_like.pop(1)},",
    end=" ",
)
things_i_like.insert(1, "stationery")
print(f"let's change it to just {things_i_like[1]}\n")

print(
    'Ohhh, s**t, I forgot I included "physical books"; I want to erase it from my list because now I only read on Kindle'
)
things_i_like.remove("physical books")
print(f"{things_i_like} oh! It works\n")

print("I remember that i like cooking too, let's add it at the end of the list")
things_i_like.append("cooking")
print(
    f"I'm gonna count every item on my list 1,2,3... omg I have {len(things_i_like)} items in total\n"
)

things_i_like.reverse()
print(f"Oops, while counting the items I put my list backwards. Look {things_i_like}\n")

del things_i_like[5]
del things_i_like[4]
del things_i_like[3]
del things_i_like[2]
del things_i_like[1]
del things_i_like[0]
print(f"Hmmm. I'm gonna start over {things_i_like}")
