#from functions import get_todos, write_todos
import functions
import time

now = time.strftime("%b %d, %Y %H:%M:%S")
print("It is", now)
while True:
    user_action = input("Type add, show, edit, delete or exit: ")
    user_action = user_action.strip()

    if user_action.startswith("add"):
        todo = user_action[4:]

        todos = functions.get_todos()

        todos.append(todo + "\n")

        functions.write_todos(todos)

    elif user_action.startswith("show"):
        todos = functions.get_todos()

        #new_todos = [item.strip("\n") for item in todos]

        for index, item in enumerate(todos):
            item = item.strip("\n")
            row = f"{index +1}:{item}"
            print(row)
    elif user_action.startswith("edit"):
        try:
            num = int(user_action[5:])
            print(num)
            num = num -1

            todos = functions.get_todos()
            new = input("Enter a new todo: ") + "\n"
            todos[num] = new

            functions.write_todos(todos)
        except ValueError:
            print("Your command is not a number.")
            #user_action = input("Type add, show, edit, delete or exit: ")  feel useless, maybe make code more efficient?
            #user_action = user_action.strip()
            continue



    elif user_action.startswith("delete"):
        try:
            num = int(user_action[7:]) -1

            todos = functions.get_todos()

            todo_to_remove = todos[num].strip('\n')
            todos.pop(num)

            functions.write_todos(todos)

            message = f"Todo {todo_to_remove} was removed from the list."
            print(message)
        except IndexError:
            print("Your number is not on the list.")
            continue

    elif user_action.startswith("exit"):
        break

    else:
        print("invalid input")



print("bye")
