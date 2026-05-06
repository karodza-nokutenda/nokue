classroom = []

def generate_status(grade):
    if grade>= 80: "distinction"
    if grade>= 50: "pass"
    return "redo"

while True:
    name = input("name or 'exit': ")
    if name == "exit": break
    score = int(input("score:"))
    classroom.append(name)

    for name in classroom:
        print(f"name:['name'], score:['score'], status:['status']")