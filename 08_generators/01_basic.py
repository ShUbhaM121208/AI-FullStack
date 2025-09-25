def serve_chai():
    yield "Boil water"
    yield "Steep tea"
    yield "Add milk"
    yield "Add sugar"
    yield "Pour in cup"
stall = serve_chai()

print(next(stall))# Boil water
print(next(stall))# Steep tea

# for cup in stall:
#     print(cup)