#   {"dravid":dev,"sachin":dev,"virat":dev,"yuvraj":dev}

import statistics 
players = {}
filenames = ["dravid.txt","sachin.txt","virat.txt","yuvraj.txt"]
for filename in filenames:
    player = filename.replace(".txt","")
    strike_rates = []
    fobj = open(filename,"r")
    for line in fobj:
        columns = line.split()

        runs = int(columns[2])
        balls = int(columns[3])

        strike_rate = runs/balls*100
        strike_rates.append(strike_rate)
    deviation = statistics.stdev(strike_rates)    
    players[player] = deviation 


deviations  = []
for player,deviation in players.items():
    deviations.append((deviation,player))

deviations.sort()
print(deviations)

deviations[0]













'''
fobj = open("dravid.txt","r")

strike_rates = []
for line in fobj:
    columns = line.split()

    runs = int(columns[2])
    balls = int(columns[3])

    strike_rate = runs/balls*100
    strike_rates.append(strike_rate)

import statistics 
deviation = statistics.stdev(strike_rates)
print(deviation)

'''