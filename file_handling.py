# Importing Path class to handle file and directory paths
from pathlib import Path

# Importing os module for file deletion operation
import os


# Function to read all files and folders in current directory (recursively)
def readfileandfolder():
    path = Path('')  # Current directory
    items = list(path.rglob('*'))  # rglob('*') recursively gets all files and folders
    
    # Enumerate to print index number with each item
    for i, items in enumerate(items): 
        print(f"{i+1}: {items}")


# Function to create a new file
def creatfile():
    try:
        readfileandfolder()  # Show existing files/folders
        
        filename = input("Enter file name to create: ")
        p = Path(filename)  # Create Path object
        
        # Check if file does not exist and is a file
        if not p.exists() and p.is_file():
            
            # Open file in write mode (creates file if not exists)
            with open(p, 'w') as f:
                data = input ("what do you want to write in this file: ")
                f.write(data)  # Writing data into file
            
            print(f"{filename} CREATED SUCCESSFULLY.")
        
        else:
            print("file already exist.")
            
    except Exception as err:
        # Catching and printing any runtime error
        print(f"An error occurred as {err}.")


# Function to read a file
def readfile():
    try:
        readfileandfolder()  # Show files/folders
        
        name = input("which file you want to read: ")
        p = Path(name)
        
        # Check if file exists and is a file
        if p.exists() and p.is_file():
            
            # Open file in read mode
            with open(p, 'r') as f:
                data = f.read()  # Read entire content
                print(data)
            
            print("READED SUCCESSFULLY.")
        
        else:
            print(f"{name} file does not exits.")
    
    except Exception as err:
        print(f'An error accured as {err}.')


# Function to update a file (rename, overwrite, append)
def updatefile():
    try:
        readfileandfolder()  # Show files/folders
        
        name = input("Tell which file you want to update: ")
        p = Path(name)
        
        # Check if file exists and is a file
        if p.exists() and p.is_file():
            
            # Display update options
            print("press 1 for changing the name of your file: ")
            print("press 2 for overwriting your file: ")
            print("press 3 to append data on your file: ")

            response = int(input("Enter you response: "))

            # Option 1: Rename file
            if response == 1:
                new_name = input("Enter new file name: ")
                p2 = Path(new_name)
                p.rename(p2)  # Rename operation
            
            # Option 2: Overwrite file content
            elif response == 2:
                with open(p, 'w') as f:
                    data = input("Enter data you want to overwrite your file with: ")
                    f.write(data)
            
            # Option 3: Append data to file
            elif response == 3:
                with open(p, 'a') as f:
                    data = input("Enter data to update in your file: ")
                    f.write(" "+data)
        
        else:
            print("FILE DOES NOT EXIST.")
    
    except Exception as err:
        print(f"An error accured as {err}")


# Function to delete a file
def deletefile():
    try:
        readfileandfolder()  # Show files/folders
        
        name = input("which file do you want to delete? ")
        p = Path(name)
        
        # Check if file exists and is a file
        if p.exists() and p.is_file():
            
            os.remove(p)  # Delete file
            print("FILE DELETED SUCCESSFULLY.")
        
        else:
            print("file does not exist.")
    
    except Exception as err:
        print(f"An error occured as {err}")


# ----------- Main Menu Section -----------

# Displaying menu options
print("Press 1 for creating a file")
print("Press 2 for read a file")
print("Press 3 for updating a file")
print("Press 4 for deleting a file")

# Taking user choice
check = int(input("Please tell you response: "))

# Calling respective function based on user choice
if check == 1:
    creatfile()

elif check == 2:
    readfile()

elif check == 3:
    updatefile()

elif check == 4:
    deletefile()
else:
    print("Invalid choice.")