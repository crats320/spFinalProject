'''

  * Class: 44-141 Computer Programming I

  * Author: Cami Camp

  * Description: Program to check student information from a different file when prompted by the user.

  * Due: 11-13-24

  * I pledge that I have completed the programming assignment independently.

  * I have not copied the code from a student or any source.

  * I have not given my code to any other student and will not share this code with anyone under any circumstances.

'''

# read input file for meal plans and print how many students are in each plan
def mealPlan(fileInput):
    
    bronzeCount = 0
    silverCount = 0
    goldCount = 0
    readFile = open(fileInput, "r")
    
    # go through each line and add to count
    for line in readFile:
        
        # look for gold in the line
        count = line.find("Gold")
        if (count != -1):
            goldCount += 1
        
        # if gold cant be found, look for silver
        else:
            count = line.find("Silver")
            if (count != -1):
                silverCount += 1
            
            # if silver cant be found, look for bronze
            else:
                count = line.find("Bronze")
                if (count != -1):
                    bronzeCount += 1
    
    readFile.close()
    
    # print meal plant counts
    print("\nThe meal plan counts:\nGold:", goldCount, "\nSilver:", silverCount, "\nBronze:", bronzeCount, "\n")



# give the avergae gpa for every student at 2 decimal places
def avgGPA(fileInput):
    
    count = 0
    average = 0
    readFile = open(fileInput, "r")
    
    # find the gpa in the info and split it out, then add it to the average and add to count
    for line in readFile:
        info = line.split(" ")
        average += float(info[2])
        count += 1
    
    readFile.close()
    average /= count
    
    # print the average gpa to 2 decimal points
    print("\nThe average gpa is: {:.2f}\n".format(average))



# check how many freshman through seniors there are by credit hours
def creditHours(fileInput):
    
    freshmanCount = 0
    sophomoreCount = 0
    juniorCount = 0
    seniorCount = 0
    readFile = open(fileInput, "r")
    
    for line in readFile:
        info = line.split(" ")
        
        # if 30 or less credit hours add to freshman count
        if (int(info[3]) <= 30):
            freshmanCount += 1
        
        # if 31 through 60 credit hours, add to sophomore count
        elif (int(info[3]) <= 60):
            sophomoreCount += 1
        
        # if 61 through 90 credit hours, add to junior count
        elif (int(info[3]) <= 90):
            juniorCount += 1
        
        # if above 90 credit hours add to senior count
        elif (int(info[3]) > 90):
            seniorCount += 1
    
    readFile.close()
    
    # print the amount of freshmen through seniors
    print("\nFreshman:", freshmanCount, "\nSophomore:", sophomoreCount, "\nJunior:", juniorCount, "\nSenior:", seniorCount, "\n")



# check enrollment status for inputted student
def enrollmentSubmit(lastName, fileInput):
    
    success = 0
    readFile = open(fileInput, "r")
    
    # look for students last name in list
    for line in readFile:
        student = line.find(lastName)
        
        # if the student's name is found split it into a list to be checked for enrollment
        if (student != -1):
            success = 1
            checkEnrollment = line.split(" ")
    
    # if success got ticked on check to see if the student is enrolled or not
    if (success == 1):
        if (checkEnrollment[6] == "True\n"):
            print("\n{} has enrolled\n".format(lastName))
        
        else:
            print("\n{} has not enrolled\n".format(lastName))
    
    # if student was not found in file return error
    else:
        print("\nStudent not found\n")
    
    readFile.close()

# --------------------

# header and ask for input before starting loop
print("Welcome to the Enrollment Center!\n\n")
controlInput = int(input("Please enter a menu option or enter 0 to stop program:\n1. Meal Plan\n2. Avg GPA\n3. Status\n4. Enrollment\nEnter Choice: "))

while (controlInput != 0):
    
    # run the meal plan function
    if (controlInput == 1):
        mealPlan("studentInfo.txt")
    
    # run the function
    elif (controlInput == 2):
        avgGPA("studentInfo.txt")
    
    # run the credit hours function
    elif (controlInput == 3):
        creditHours("studentInfo.txt")
    
    # run the enrollment check function
    elif (controlInput == 4):
        lastName = input("\nPlease enter a last name to check enrollment on: ")
        enrollmentSubmit(lastName, "studentInfo.txt")
    
    # print invalid input for anything other than 1-4
    else:
        print("Invalid Input\n")
    
    controlInput = int(input("Please enter a menu option or enter 0 to stop program:\n1. Meal Plan\n2. Avg GPA\n3. Status\n4. Enrollment\nEnter Choice: "))

# when the loop ends thank the user
print("\nThank you for using the Enrollment Center!")