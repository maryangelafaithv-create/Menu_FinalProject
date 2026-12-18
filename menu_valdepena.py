#final project
#menu_valdepena

#=================== PYTHON LESSON MENU ===================

student_name = input("Good day! Please enter your name: ")
student_yearsection = input("Enter your year and section: ")
wants_lesson = input("Would you like to start learning python? (YES/NO): ").strip().upper()

display_name = student_name.title()
display_section = student_yearsection.title()
print(f"\nStudent: {display_name}\nSection: {display_section}\n")

if wants_lesson == "NO":
    print("Okay, Thank you and see you next time!")
elif wants_lesson != "YES":
    print("Please enter a valid answer, YES or NO only. Thank you!")

while wants_lesson == "YES":
    print("\n=============== MAIN MENU ===============")
    print("1. Printing in Python")
    print("2. Variables in Python")
    print("3. Conditional Statements")
    print("4. Looping Statements")
    print("5. Lists")
    print("6. Dictionaries")
    print("7. Functions")
    print("8. Exit\n")
    main_choice = input("Pick a topic: ")

    #---------------------------------------------------------
    # 1. PRINTING
    #---------------------------------------------------------
    if main_choice == "1":
        while True:
            print("\n=============== PRINTING ===============")
            print("1. Basic printing")
            print("2. Strings and concatenation")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\n------------ Basic Printing ------------")
                print("Code:")
                print('print("Hello")\nprint("Student")\nprint("Project")')
                print("\nOutput:\nHello\nStudent\nProject")
                print("----------------------------------------")

            elif pick == "2":
                print("\n------- Strings and Concatenation -------")
                print("Variable\tValue")
                print('first  \t=\t"God"\nsecond \t=\t"Bless"\nthird  \t=\t"You!"')
                print('\nCode:\nprint(first + " " + second + " " + third)')
                print("\nOutput:\nGod Bless You!")
                print("\nPrinting a new line:")
                print('print("Line one\\nLine two")')
                print("\nOutput:\nLine one\nLine two")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 2. VARIABLES
    #---------------------------------------------------------
    elif main_choice == "2":
        while True:
            print("\n=============== VARIABLES ===============")
            print("1. Computing with variables (sample run)")
            print("2. Explanation of the code")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\n----------------------------------------")
                print("Enter the length: 9")
                print("Enter the width: 5")
                print("Area of the rectangle: 45")
                print("----------------------------------------")

            elif pick == "2":
                print("\n----------------------------------------")
                print('length = int(input("Enter the length: "))')
                print('width = int(input("Enter the width: "))')
                print("area = length * width")
                print('print("Area of the rectangle:", area)')
                print("\nlength and width store the numbers typed in,")
                print("area stores their product, and print shows it.")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 3. CONDITIONAL STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "3":
        while True:
            print("\n========== CONDITIONAL STATEMENTS ==========")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA conditional statement lets a program")
                print("choose what to do depending on whether")
                print("a condition is True or False.")
                print('It follows the idea "If this, then that."')

            elif pick == "2":
                print("\n----------------------------------------")
                print("EXAMPLE: GRADE CHECKER\n")
                print('score = int(input("Enter your grades: "))\n')
                print("if score >= 90:")
                print('    print("Excellent!")')
                print("elif score >= 75:")
                print('    print("Passed")')
                print("elif score >= 0:")
                print('    print("Failed, study harder")')
                print("else:")
                print('    print("Invalid score")')
                print("\nOUTPUT:")
                print("score = 95  ->  Excellent!")
                print("score = 80  ->  Passed")
                print("score = 60  ->  Failed")
                print("score = -5  ->  Invalid score")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 4. LOOPING STATEMENTS
    #---------------------------------------------------------
    elif main_choice == "4":
        while True:
            print("\n============ LOOPING STATEMENTS ============")
            print("1. Definition")
            print("2. For loop sample (try it!)")
            print("3. While loop sample")
            print("4. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA loop is a control structure that repeats a block of code again and again")
                print("until a condition is no longer met or all items")
                print("in a collection have been processed.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("FOR LOOP: MULTIPLICATION TABLE\n")
                print('base = int(input("Enter a number: "))')
                print("for times in range(1, 9):")
                print('    print(base, "x", times, "=", base * times)')
                print("\nNow you try it!")
                try:
                    base = int(input("Enter a number: "))
                    for times in range(1, 9):
                        print(base, "x", times, "=", base * times)
                except ValueError:
                    print("That is not a whole number.")
                print("----------------------------------------")

            elif pick == "3":
                print("\n----------------------------------------")
                print("WHILE LOOP: COUNTDOWN\n")
                print("count = 5")
                print("while count > 0:")
                print("    print(count)")
                print("    count -= 1")
                print('print("Liftoff!")')
                print("\nOUTPUT:")
                print("5\n4\n3\n2\n1\nLiftoff!")
                print("----------------------------------------")

            elif pick == "4":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 5. LISTS 
    #---------------------------------------------------------
    elif main_choice == "5":
        while True:
            print("\n================ LISTS ================")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA list is a built-in structure and an ordered collection of items")
                print("stored under one name. Each item is reached by")
                print("its index, which starts counting at 0.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("LIST SAMPLE PROGRAM\n")
                print("#            0       1        2")
                print('flowers = ["rose", "tulips", "lily"]')
                print('flowers.append("gumamela")')
                print("print(flowers[1])")
                print("print(flowers)")
                print("\nOUTPUT:")
                print("tulips")
                print("['rose', 'tulips', 'lily', 'gumamela']")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 6. DICTIONARIES
    #---------------------------------------------------------
    elif main_choice == "6":
        while True:
            print("\n============== DICTIONARIES ==============")
            print("1. Definition")
            print("2. Sample program")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\nA dictionary stores data as key:value pairs")
                print("inside curly braces { }. You look up a value")
                print("by using its key.")

            elif pick == "2":
                print("\n----------------------------------------")
                print("DICTIONARY SAMPLE PROGRAM\n")
                print("student = {")
                print('    "name": "Angela",')
                print('    "age": 19,')
                print('    "hobbies": ["Watching", "Painting", "Dressing up"]')
                print("}")
                print('student["age"] = 19')
                print('print(student["name"])')
                print('print(student["hobbies"][1])')
                print('print(student["age"])')
                print("\nOUTPUT:")
                print("Angela\nPainting\n19")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 7. FUNCTIONS
    #---------------------------------------------------------
    elif main_choice == "7":
        while True:
            print("\n================ FUNCTIONS ================")
            print("DEFINITION:")
            print("A function is a reusable, named block of code that")
            print("does one job and runs only when it is called.\n")
            print("1. Common list functions")
            print("2. Functions that return a value")
            print("3. Back to main menu\n")
            pick = input("Enter a number: ")

            if pick == "1":
                print("\n----------------------------------------")
                print("append() ---> add an item at the end")
                print("insert() ---> add an item at a chosen position")
                print("remove() ---> delete an item by its value")
                print("pop()    ---> delete an item by its position")
                print("----------------------------------------")

            elif pick == "2":
                print("\n----------------------------------------")
                print("Example #1\n")
                print("def square(n):")
                print("    return n * n")
                print("answer = square(9)")
                print("print(answer)")
                print("\nOUTPUT:\n81")
                print("\n----------------------------------------")
                print("Example #2\n")
                print("def introduce(person, grade):")
                print('    line1 = f"Hi, I am {person}"')
                print('    line2 = f"I am in {grade}"')
                print('    return line1 + "\\n" + line2')
                print('print(introduce("Angela", first year))')
                print("\nOUTPUT:\nHi, I am Angela\nI am a first year student")
                print("----------------------------------------")

            elif pick == "3":
                break
            else:
                print("Invalid choice, please try again.")

    #---------------------------------------------------------
    # 8. EXIT
    #---------------------------------------------------------
    elif main_choice == "8":
        print("Okay, Thankyou and Goodbye!")
        break

    else:
        print("Invalid choice, please pick 1 to 8.")

else:
    print("Thank you for your time, Have a great day!")

