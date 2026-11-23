medical_cause = input ("do you have a medical cause for your condition? (yes/no): ")
if medical_cause == "yes":
    print ("you are allowed")
else:
    attendence = int(input("Enter the student's attendance (0-100): "))
    if attendence >= 75:
        print ("you are allowed")
    else:
        print ("you are not allowed")
    