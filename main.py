print("Welcome to Task Manager!")
tasks=[]
try:
    with open("tasks.txt","r") as file:
        for line in file:
            tasks.append(line.stri())
except FileNotFoundError:
    pass
while True:
    task=input("Enter a task or type done to end registration:")
    if task=="done":
        break
    tasks.append(task)
    print("TASK(S):",task)
with open("tasks.txt","w") as file:
    for x in tasks:
        file.write(x)
print("All your task(s)")
for x in tasks:
    print(x)
