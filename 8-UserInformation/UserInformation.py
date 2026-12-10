#UserInformation.py


"""This program has a custom class that stores and prints a users information.
The main program takes the users information and then calls upon the class."""



class UserInformation:
    """UserInformation class will be used to store and print a users first
    name, last name, street address, town, state and email."""
    
    
    def __init__(self, UserFirstName, UserLastName, UserStreetAddress, UserTown, UserState, UserEmail):
        self.UserFirstName = UserFirstName
        self.UserLastName = UserLastName
        self.UserStreetAddress = UserStreetAddress
        self.UserTown = UserTown
        self.UserState = UserState
        self.UserEmail = UserEmail
        
        
        
    def DisplayName(self):
        """This method displays the name of the user."""
        self.UserLastName = self.UserLastName.upper()
        self.UserFirstName = self.UserFirstName.upper()
        print(f"{self.UserLastName}, {self.UserFirstName}")
        
        
    def DisplayAddress(self):
        """This method displays the address of the user."""
        self.UserStreetAddress = self.UserStreetAddress.upper()
        self.UserTown = self.UserTown.upper()
        self.UserState = self.UserState.upper()
        print(f"{self.UserStreetAddress}")
        print(f"{self.UserTown}, {self.UserState}")
        
counter = 1

decision = input("Enter STOP to end. Press any key + ENTER to continue.")
decision = decision.upper()        
while decision != "STOP":
    fname = input("Enter your first name:")
    lname = input("Enter your last name:")
    sname = input("Enter your street address:")
    tname = input("Enter your town:")
    stname = input("Enter your state:")
    ename = input("Enter your email address:")
    info = UserInformation(fname, lname, sname, tname, stname, ename)
    print(f"User {counter}:")
    counter += 1
    info.DisplayName()
    info.DisplayAddress()
    decision = input("Enter STOP to end. Press any key + ENTER to continue.")
    decision = decision.upper()
    
    

        