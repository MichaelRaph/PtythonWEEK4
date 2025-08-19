# File Read & Write Challenge

try:
    with open("input.txt", "r") as inFile: 
     content = inFile.read()
     Modified_data = content.upper

    with open ('output.txt','w') as outFile :
     outFile.write(Modified_data)
     print("File has been read and modified content written to 'output.txt'.")

except FileNotFoundError:
    print("Error: 'input.txt' does not exist.")




# Error Handling Lab

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        data = file.read()
        print(data)
except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
except PermissionError:
    print(f"Error: You don’t have permission to read '{filename}'.")
finally:
    file.close()  
