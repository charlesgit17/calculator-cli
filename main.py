import calculator
import file_manager

calc = calculator.system_calculation()
file_manager = file_manager.System_File_Handle("history.txt")

def input_user():
    a = int(input("number 1 : "))
    b = int(input("number 2 : "))
    return a, b

while True:
    print("<<<< Menu >>>>")
    print("1. calculator")
    print("2. read_history")
    print("3. reset all history")
    print("4. deleted choice history")
    print("5. exit system")

    try:
        choice_menu = int(input("enter number : "))

        if choice_menu == 1:
           while True:
               print("1. add")
               print("2. subtract")
               print("3. multiply")
               print("4. divide")
               print("5. back to menu")

               choice_calculator = int(input("enter number : "))

               if choice_calculator == 1:
                  a, b = input_user()
                  op = "+"
                  hasil = calc.add(a, b)
                  file_manager.save_history(f"{a} {op} {b} : {hasil}")
                  print(hasil)

               elif choice_calculator == 2:
                    a, b = input_user()
                    op = "-"
                    hasil = calc.subtract(a, b)
                    file_manager.save_history(f"{a} {op} {b} : {hasil}")
                    print(hasil)

               elif choice_calculator == 3:
                    a, b = input_user()
                    op = "×"
                    hasil = calc.multiply(a, b)
                    file_manager.save_history(f"{a} {op} {b} : {hasil}")
                    print(hasil)


               elif choice_calculator == 4:
                    a, b = input_user()
                    op = "÷"
                    hasil = calc.divide(a, b)
                    file_manager.save_history(f"{a} {op} {b} : {hasil}")
                    print(hasil)

               elif choice_calculator == 5:
                    print("back to menu")
                    break

        elif choice_menu == 2:
             print(file_manager.read_history())

        elif choice_menu == 3:
             file_manager.reset_all_history()
             print("all history deleted")

        elif choice_menu == 4:
             print(file_manager.read_history())
             choice_history = int(input("Choose history number to delete: "))
             result = file_manager.deleted_choice_history(choice_history - 1 )
             print(result)

        elif choice_menu == 5:
             print("system out")
             break

        else:
             print("wrong input")

    except ValueError:
        print("wrong input")

    except ZeroDivisionError:
        print("cannot divide by zero")

