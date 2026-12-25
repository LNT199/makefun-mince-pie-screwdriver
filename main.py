entry = "You said hide it where Dad never looks, so I put it inside me. He's searched the oven twice. Now he's looking for a screwdriver."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
