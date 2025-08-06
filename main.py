from pathlib import Path
import os

def read_fileandfolder():
    path = Path('')
    items = list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} : {items}")

def createfile():
    try:
        read_fileandfolder()
        name=input("please tell your file name you want to create : ")
        p=Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("what you want to write in this file: ")
                fs.write(data)
            print(f"FILE CREATED SUCCESSFULLY")
        else:
            print("This file already exits")
    except Exception as err:
        print(f"An arror occured as {err}")

def  readfile():
    try:
        read_fileandfolder()
        name = input("which file you want to read : ")
        p=Path(name)
        if p.exists() and p.is_file():
            with open(p,"r") as fs:
                data = fs.read()
                print(data)
            print("Readed sccessfully")
        else:
            print("the file doesn't exits")
    except Exception as err:
        print(f" An error occored {err}")


def updatefile():
    try:
        name = input("Tell which file you want to update : ")
        p = Path(name)
        if p.exists and p.is_file():
            print("press 1 for changing the name of your file : ")
            print("press 2 for overwriting the content of your file : ")
            print("press 3 for appending some content in your file : ")
        
        res = int(input("Tell your response : "))
        
        if res == 1:
            name2=input("Tell your new file name : ")
            p2 = Path(name2)
            p.rename(p2)
        if res ==2 :
            with open(p,"w") as fs:
                data = input("Tell what you want to write this will overwrite the content ")
                fs.write(data)
                print("Overwriten successfully")
        if res == 3 :
            with open(p,"a") as fs:
                data = input("Tell what you want to append in the content ")
                fs.write(" "+data)
                print("Appended Successfully ")
        
    except Exception as err :
        print(f"An error occured {err} ")

def deletefile():
    try:
        read_fileandfolder()
        name = input("Enter the name of the file you want to delete : ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)

            print("File removed Successfully ")
        else:
            print("No such file exits ")
    except Exception as err:
        print(f"An error occured {err}")


print("Press 1 for creating a file")
print("Press 2 for reading a file")
print("Press 3 for writing a file")
print("Press 4 for deleting a file")

check = int(input("please tell your response: "))

if check == 1:
    createfile()

if check == 2:
    readfile()
    
if check == 3:
    updatefile()

if check == 4:
    deletefile()











