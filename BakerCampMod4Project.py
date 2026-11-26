'''

  * Class: 44-141 Computer Programming I

  * Author: Haley Baker and Cami Camp

  * Description: Program to generate usernames from files and passwords.

  * Due: 10-29-24

  * We pledge that we have completed the programming assignment independently.

  * We have not copied the code from a student or any source.

  * We have not given our code to any other student and will not share this code with anyone under any circumstances.

'''

# import modules and set up variables
import random
password_length = 12
specialGenerated = False

# get user input and start loop
userAsk = input("** Menu **\n'u' to create usernames from a file\n'p' to generate a password or\n'q' to quit\nEnter a command: ")

while (userAsk != "q"):
    
    # username generation
    if (userAsk == "u"):
        
        # ask for file name and open files
        userFileName = input("Enter the file name: ")
        inputFile = open(userFileName, "r")
        outputFile = open("output.txt", "w")
        
        # for each line in file split it up and make a username
        for name in inputFile:
            nameList = name.split(",")
            
            # assign variables and make strings lowercase
            firstName = nameList[0].lower()
            lastName = nameList[1].lower()
            idNum = nameList[2]
            
            # write the username
            outputFile.write(lastName[:4] + firstName[:3] + idNum[-3:])
        
        # close files and confirm the procedure
        inputFile.close()
        outputFile.close()
        
        print("Usernames successfully created and written to file", end="")
    
    # password generation
    elif (userAsk == "p"):
        print("Password is: ", end="")
        
        specialGenerated = False
        # for loop for length of password
        for x in range(password_length):
            
            # random character generations with ASCII codes
            upperLetters = random.randint(65,90)
            lowerLetters = random.randint(97,122)
            specialChars = random.randint(35,38)
            digits = random.randint(48,57)
            
            # check if special characters have been generated
            if (specialGenerated == True):
                randomizerChars = random.randint(1,3)
            
            else:
                randomizerChars = random.randint(1,4 + x)
            
            # generate random special character
            if (x == 11) and (specialGenerated == False):
                randomSpecialChr = chr(specialChars)
                print(randomSpecialChr, end="")
            
            else:
                if (randomizerChars == 1):
                    randomUpper = chr(upperLetters)
                    print(randomUpper, end="")
                
                elif (randomizerChars == 2):
                    randomLower = chr(lowerLetters)
                    print(randomLower, end="")
                
                elif (randomizerChars == 3):
                    randomDigit = chr(digits)
                    print(randomDigit, end="")
                
                else:
                    catchAllspecial = chr(specialChars)
                    print(catchAllspecial, end="")
                    specialGenerated = True
    
    # invalid input
    else:
        print("Invalid input", end="")
    
    userAsk = input("\n\n** Menu **\n'u' to create usernames from a file\n'p' to generate a password or\n'q' to quit\nEnter a command: ")

print("Thank you for using the username/password generator")