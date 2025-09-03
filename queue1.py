from queue import Queue 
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


            

from time import time 

now = time()

extract()
clean()
hike()

stop = time()

while True:
    salary = q3.get()
    if salary == None:
        break
    print(salary)

print(stop - now)