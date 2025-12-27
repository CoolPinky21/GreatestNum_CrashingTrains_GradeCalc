################################################################################
# A/DD.02 

# TODO: Q.1: The Greatest Number

# TODO: Q.2: More Crashing Trains

# TODO: Q.3: Percentages and Letters

# Remember, 'main' is the first function that runs!

# TODO: Test Q.1
# TODO; My functions
#find the greatest number out of 4

def greatest_of_four(input1, input2, input3, input4):
    #inputs of my numbers

    if (input1 > input2) and (input1 > input3) and (input1 > input4):
        print (input1, "is the largest number")
        return input1
    else:
        pass
    if (input2 > input3) and (input2 > input4):
        print (input2, "is the largest number")
        return input2
    else:
        pass
    if (input3 > input4):
        print (input3, "is the largest number")
        return input3
    else:
        print (input4, "is the largest number")
        return input4
    





# TODO: Test Q.2

# TODO; My functions
#Decides if two trains will crash depending on their speed and distance
def absoluteValue(num): #making my own absolute value sign
        if num < 0:
            return num * -1.0
        else:
            return num
def determine_crash(velA, velB, distance):

        velA *= 60.0 #(m/s) to (m/min)
        velB *= 60.0 #(m/s) to (m/min)
        distance *= 1000.0 #km to m
        
        if (velA == 0) and (velB == 0): #trains not moving
            print("The trains are fine")
            return   # here to avoid a divide by zero error
        if (velA - velB == 0):
            print("Divide by zero error")
            return
        
        
        if (velA >= 0) and (velB >= 0) and ((velA) > (velB)): #going east and A faster than B
            minToCrash = distance/((absoluteValue(velA)) - (absoluteValue(velB)))
            print ("Crash in", minToCrash, "minutes")
            return
        elif (velA <= 0) and (velB <= 0) and ((absoluteValue(velA)) < (absoluteValue(velB))): #going west and B faster than A
            minToCrash2 = (distance/((absoluteValue(velA)) - (absoluteValue(velB)))) * -1
            print ("Crash in", minToCrash2, "minutes")
            return
        elif (velA >= 0) and (velB <= 0): #trains going toward each other
            newMinToCrash = distance /(velA - velB)
            print ("Crash in", newMinToCrash, "minutes")
            return
        else:
            print("The trains are fine")
            return 


# TODO: Test Q.3
    
# TODO; My functions
#Get final weighted grade and then convert to a letter grade
#code for 3.1
def clamp(num):
    if num > 1:
        return 1
    elif num < 0:
        return 0
    else:
        return num        



def final_percentage(input1, input2, input3, input4, input5, input6):

    clamped_input1 = clamp(input1) #assignments unweighted grade
    clamped_input2 = clamp(input2) #exercises unweighted grade
    clamped_input3 = clamp(input3) #design documents unweighted grade
    clamped_input4 = clamp(input4) #knowledge checks unweighted grade
    clamped_input5 = clamp(input5) #exams unweighted grade
    clamped_input6 = clamp(input6) #final unweighted grade
    totalGrade = (clamped_input1 * 0.14) + (clamped_input2 * 0.16) + (clamped_input3 * 0.15) + (clamped_input4 * 0.05) + (clamped_input5 * 0.25) + (clamped_input6 * 0.25) #weighting all the assignments
    displayGrade = totalGrade * 100
    print (displayGrade,"%", sep="")
    return totalGrade
        
    
#code for 3.2 

def letter_grade(grade):
    grade *= 100
    if grade > 100:
        print("I")
        return
    else:
        pass
    if grade >= 94:
        print("A")
        return
    else:
        pass
    if grade >= 90:
        print("A-")
        return "A-"
    else:
        pass
    if grade >= 87:
        print("B+")
        return
    else:
        pass
    if grade >= 84:
        print("B")
        return
    else:
        pass
    if grade >= 80:
        print("B-")
        return
    else:
        pass
    if grade >= 77:
        print("C+")
        return
    else:
        pass
    if grade >= 70:
        print("C")
        return
    else:
        pass
    if grade >= 60:
        print("D")
        return
    else:
        pass
    if grade >= 0:
        print("F")
        return
    else:
        print("I")
        return
        
#put all the functions in here to make the autograder happy
def main():
    greatest_of_four(9, 18, 14, 3)
    determine_crash(0.1, 0.9, 0.6)
    final_percentage(0.939, 0.939, 0.939, 0.939, 0.939, 0.939)
    letter_grade(0.939)
    
    pass

if __name__ == "__main__":
    main()