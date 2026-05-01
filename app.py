def task():
    tasks = []
    print('-----welcome to the task management app-----')

    total_task = int(input('the no. of tasks are= '))
    for i in range(1,total_task+1):
        task_name = input(f'enter the no. of tasks, {i} = ')
        tasks.append(task_name)

    print(f'the entered tasks are {tasks}')

    while True:
        operation = int(input('the available options are:-\n1:-add\n2:-update\n3:-view\n4:-delete\n5:-exit\n'))

        def a():
            add = input('enter a new task = ')
            tasks.append(add)
            print(f'the new avaiable task {add} is added')


        def u():
            update_val = input('input the task you want to update = ')
            if update_val in tasks:
                new_val = input('input the name of the new task = ')
                index = tasks.index(update_val)
                tasks[index] = new_val
                print(f'the task {new_val} is now updated')


        def v():
            print(f'the total avaiable tasks are = {tasks}')



        def d():
            del_val = input('enter the task you want to delete = ')
            if del_val in tasks:
                ind = tasks.index(del_val)
                del tasks[ind]
                print(f'the task {del_val} is deleted')


        def e():
            print('the application is now closed')
            


        if operation == 1:
            a()

        elif operation == 2:
          u()

        elif operation == 3:
            v()

        elif operation == 4:
            d()

        elif operation == 5:
            e()
            break

        else:
            print('invalid')

task()

