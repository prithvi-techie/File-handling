#CRUD
from pathlib import Path

def showfiles():
    path = Path("")
    items = list(path.iterdir()) #rglob func : shows files/folder/sub files present in the current directory, while iterdir() : shows only folder/ and files
    for i, items in enumerate(items): #saving i-index, and items-values, differently we use enumerate func.
        print(f"{i+1} : {items}") #i+1 - index 1




def createfile():
    try: 
        showfiles()
        name = input("Please enter your file name: ")
        p = Path(name)
        if not p.exists: 
            with open(p,"w") as fs:
                data = input("what you want to write: ")
                fs.write(data)
            print(f"{name} FILE CREATED SUCCESSFULLY")
        else:
            print("This file already exists")
    except Exception as err:
        print(f"An error eccured as {err}")


print("Press 1 for Creating a file: ")
print("Press 2 for Reading a file: ")
print("Press 3 for Updating a file: ")
print("Press 4 for Deleting a file: ")

check = int(input("Please enter your response: "))

if check == 1:
    createfile()