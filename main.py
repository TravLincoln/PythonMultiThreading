# multithreading = Used to perform multiple tasks concurrently (multitasking)
#                  Good for I/O bound tasks like reading files or fetching data from API's
#                  threading.Thread(target = my_function)

import threading
import time

# walk dog function takes 8 seconds
def walk_dog(first_name, last_name):
    time.sleep(8)
    print(f"{first_name} {last_name} has been walked.")

# taking out trash function takes 2 seconds
def take_out_trash():
    time.sleep(2)
    print("Trash has been taken out.")

# get mail function takes 4 seconds
def get_mail():
    time.sleep(4)
    print("Mail received.")



# functions will execute concurrently.
# Tasks will finish in different order compared to when not multi threading

# args() will be a tuple
# if there is only one argument, we must end the argument with an "," to let python know this is a tuple
chore1 = threading.Thread(target=walk_dog, args=("Scooby", "Doo"))
chore1.start()

chore2 = threading.Thread(target=take_out_trash)
chore2.start()

chore3 = threading.Thread(target=get_mail)
chore3.start()


# how to wait for all threads to finish
# with join method, we will wait for the threads to finish before continuing the program
chore1.join()
chore2.join()
chore3.join()


print("All chores are complete")

