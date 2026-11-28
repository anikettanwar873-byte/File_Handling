from pathlib import Path
import os
def createFile():
    try:
        name = input("Enter your File name: ")
        path = Path(name)
        if not path.exists():
            data = input("Enter a data which u wish to add in your file: ")
            with open(path,"w") as f:
                f.write(data)
            print("File Created Successfully!")
        else:
            print("Error file name already exist")
    except Exception as err:
        print(f"an error occured as {err}")
        
def readFile():
    try:
        name = input("Enter a File name: ")
        path = Path(name)
        if path.exists():
            with open(path,"r") as f:
                content = f.read()
                print(f"Your content is:\n{content}")
        else:
            print("No such file exists")
    except Exception as err:
        print(f"An error occured as {err}")

def updateFile():
    try:
        name = input("Enter a file name: ")
        path = Path(name)
        if path.exists():
            print("Operations")
            print("1. Renaming a file")
            print("2. Appending the content")
            print("3. Overwriting the file")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                newname = input("Enter a new name of your file: ")
                new_path = Path(newname)
                if not new_path.exists():
                    path.rename(new_path)
                    print("Rename Successfully!")
                else:
                    print("File already exists!")
            elif choice == 2:
                with open(path,"a") as f:
                    data = input("Enter a content: ")
                    f.write(" \n"+data)
                print("Appending Successfully!")
            elif choice == 3:
                with open(path,"w") as f:
                    data = input("Enter your content: ")
                    f.write(data)
                print("Overwrite Successfully!")
    except Exception as err:
        print(f"Some error occured as {err}")

def deleteFile():
    try:
        name = input("Enter a File name: ")
        path = Path(name)
        if path.exists():
            path.unlink() #delete the file
            print("File deleted Successfully!")
        else:
            print("Error No such file exists")
    except Exception as err:
        print(f"Some error occured as {err}")

print("1 for create the file")
print("2 for read the file")
print("3 for update the file")
print("4 for delete the file")
a = int(input("\nEnter Your Response: "))
if(a==1):
    createFile()
elif(a==2):
    readFile()
elif(a==3):
    updateFile()
else:
    deleteFile()