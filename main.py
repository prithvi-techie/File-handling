#CRUD
from pathlib import Path
import os

def showfiles():
    path = Path("")
    items = list(path.iterdir()) #rglob func : shows files/folder/sub files present in the current directory, while iterdir() : shows only folder/ and files
    for i, items in enumerate(items): #saving i-index, and items-values, differently we use enumerate func.
        print(f"{i+1} : {items}") #i+1 - index 1

def createfile():
    try:
        showfiles()
        name = input("Enter the name of file you want to create: ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("What you want to write: ")
                fs.write(data)
            print("File created successfully")
        else:
            print("This file already exists")
    except Exception as err:
        print(f"An error occured as {err}")

def readfile():
    try:
        showfiles()
        name = input("Enter the name of file you want to read: ")
        p = Path(name)
        if p.exists and p.is_file():
            with open(p,"r") as fs:
                data = fs.read()
                print(data)

            print("FILE READED SUCCEFULLY")
        else:
            print("File does not exists")
    except Exception as err:
        print(f"An error occured as {err}")

def updatefile():
    try :
        showfiles()
        name = input("enter the name of file to update: ")
        p = Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for updating name of file: ")
            print("Press 2 overwriting in file: ")
            print("Press 3 for adding content in file: ")

            res = int(input("Enter the number: "))

            if res == 1:
                name2 = input("Write new name to update: ")
                p2 = Path(name2)
                p.rename(p2)

            if res == 2:
                with open(p,"w") as fs:
                    data = input("Enter what you want to overwrite: ")
                    fs.write(data)

            if res == 3:
                with open(p,"a") as fs:
                    data = input("Enter thye data you want to append: ")
                    fs.write(" " + data)
    except Exception as err:
        print(f"An error accured as {err}")
        
def deletefile():
    showfiles()
    try:
        name = input("Enter the name of file to delete: ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            print("FILE REMOVED SUCCESSFULLY")
        else:
            print("File does not exists")
    except Exception as err:
        print(f"An error occured as {err}")


print("1 - Creting new file ")
print("2 - Reading file ")
print("3 - Updating file ")
print("4 - Deleting file ")

check = int(input("Enter your response: "))

if check == 1:
    createfile()

if check == 2:
    readfile()

if check == 3:
    updatefile()

if check == 4:
    deletefile()
