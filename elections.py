#   27 Bagalkot Gaddigoudar M BJP 459451 PatilRS M INC 292068

2,5,9

#   1. How many seats each party has won?
#   2. Who has won with the highest margin?
#   3. How many female candidates contested and how many of them actually won?


#   {"2004":?,"2009":?,"2014":?}

import re 
filenames = ["Elections2004.txt","Elections2009.txt","Elections2014.txt"]
pat = "[^0-9]"
years = {}

for filename in filenames:
    year = re.sub(pat,"",filename)

    fobj = open(filename,"r")
    margins = []
    for line in fobj:
        columns = line.split()

        winner = columns[2]
        wvotes = int(columns[5])
        rvotes = int(columns[9])

        margin = wvotes - rvotes 

        margins.append((margin,winner))
    margins.sort()
    high = margins[-1][-1]
    years[year] = high

print(years)




'''
for filename in filenames:
    year = re.sub(pat,"",filename)

    fobj = open(filename,"r")
    parties = {}
    for line in fobj:
        columns = line.split()
        wparty = columns[4]

        if wparty in parties:
            parties[wparty] = parties[wparty] + 1
        else:
            parties[wparty] = 1

    years[year] = parties

print(years)
'''