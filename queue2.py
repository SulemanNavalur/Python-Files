from queue import Queue 
from threading import Thread 
import time 

q1 = Queue()
q2 = Queue()
q3 = Queue()

def extract():
    import time 
    fobj = open("salaries.txt","r") 
    for salary in fobj:
        q1.put(salary)
        time.sleep(1/10000)
    q1.put(None)


def clean():
    while True:
        salary = q1.get()
        if salary == None:
            q2.put(None)
            break
        salary = salary.replace(",","")
        salary = int(salary)
        q2.put(salary)

def hike():
    while True:
        salary = q2.get()
        if salary == None:
            q3.put(None)
            break 
        salary = salary + 0.05*salary 
        q3.put(salary)



t1 = Thread(target = extract)            
t2 = Thread(target = clean)
t3 = Thread(target = hike)

from time import time 
now = time()

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

stop = time()

while True:
    salary = q3.get()
    if salary == None:
        break
    print(salary)

print(stop - now)