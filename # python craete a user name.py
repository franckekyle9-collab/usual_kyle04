# python craete a user name 

def create_username(first_name, last_name): # type: ignore # type error: #
    print("welcome to the username creator") # pyright: ignore[reportUnknownVariableType] # print a welcome message
    username = first_name[0].lower() + last_name.lower() # pyright: ignore[reportUndefinedVariable, reportUnknownVariableType, reportUnknownMemberType] # create username by taking the first letter of the first name and concatenating it with the last name, all in lowercase
    return username # pyright: ignore[reportUnknownVariableType]

first_name = input("Enter your first name: ") # pyright: ignore[reportUnknownVariableType] # get user input for first name
last_name = input("Enter your last name: ") # pyright: ignore[reportUnknownVariableType] # get user input for last name

username = create_username(first_name, last_name) # pyright: ignore[reportUnknownVariableType] # call the function to create a username
print(F"create your username using first name and last name: {username}") # pyright: ignore[reportUnknownVariableType] # print the created username

if __name__ == "__main__":
    print(f'the username is: {username}') # pyright: ignore[reportUnknownVariableType] # print the username when the script is run directly

else:
    print("the username is not created") # pyright: ignore[reportUnknownVariableType] # print a message if the script is imported as a module


print("the username is created successfully") # pyright: ignore[reportUnknownVariableType] # print a success message after creating the username


