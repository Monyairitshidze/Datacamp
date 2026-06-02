# Student Marks Calculator
# Create a program that:

# Takes marks for different subjects
# Uses functions to:
# calculate total marks
# calculate average


subjects = ["Maths","English","Life Sciences","Physical Sciences","Tshivenda","LO","Geography"]

def marks():

    i = 0
    subjectMarks = {}
    total_marks = 0

    while i < len(subjects):

        print('Enter subject ' + str(subjects[i]) + " Marks")
        mark = input()

        mark = int(mark)  # convert input to number

        subjectMarks[subjects[i]] = mark
        total_marks = total_marks + mark

        i = i + 1

    average = total_marks / len(subjects)

    print("\nSubject Marks:", subjectMarks)
    print("Total Marks:", total_marks)
    print("Average:", average)

marks()