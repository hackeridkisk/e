print("Welcome! This is Course 5! .Hello ______ enter the key to continue to the course")
key = input("Key:")
if key == "Ol,lz)YwAu3COmYe":
    print("Correct key! Now you will learn how to use the if else statement")
    print("The if else statement requires an indentation after the if statement and after the else statement. It looks like this.")
    print('name = input("What is your name")')
    print('if name == "Adam":')
    print('    print("Correct name!")')
    print('else:')
    print('    print("Wrong!")')
    print("In this example we have used my name as the example. If the user types Adam it will be correct because the condition is met")
    print("But if the user types anything else it will be wrong because the condition is not met.")
    ifelsestatement = input("Can you write the if statement? using name as the variable and Adam as the chosen name. Answer:")
    if ifelsestatement == 'if name == "Adam"' or 'if name == "adam"' or 'if Name == "Adam"' or 'if Name == "adam"':

        print("Correct! Now how do we type the else statement?")
        elsestatement = input("Answer:")
        if elsestatement == "else:":
            print("Correct! Now you can make your own custom if else statement")
            customifelsestatementname = input("Name of variable:")
            customifelsestatementcondition = input("Correct answer:")
            customcorrectifstatement = input("What to print if it is correct (You dont need to type the command):")
            customifwrongstatement = input("What to print if it is wrong:")
            print('if' + customifelsestatementname + ' == ' + customifelsestatementcondition + ':')
            print('     print("' + customcorrectifstatement + '")')
            print("else:")
            print('print("' + customifwrongstatement + '")')
            input("Congrats! This is the last of CodeEasier for now.")
            
        else:
            print("Sorry but wrong.")
else:
    print("Incorrect key. Retry. It is case-sensitive so make sure the capital letters and capital and lowercase letters lowercase.")
    input("")