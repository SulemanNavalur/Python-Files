import argparse 

#   fields = "1,2,6"; fields = "1,3,,,4"
def isValid(fields):
    import re 
    pat = r"^\d+(,\d+)*$"

    if re.match(pat,fields):
        return True 
    else:
        return False  

#   fields = "1,2,3"
def validIndexes(number_of_columns,fields):
    indexes = [] 
    fields = fields.split(",")
    for field in fields:
        if int(field) >= 0 and int(field) < number_of_columns:
            indexes.append(int(field))
    return indexes 

parser = argparse.ArgumentParser()


#   specifictions 
parser.add_argument("-d",type = str,dest = "delim",required = True)
parser.add_argument("-f",type = str,dest = "fields",default = "Give me each and every column")
parser.add_argument("filename",nargs="?")

#   action point 
args = parser.parse_args()


delim = args.delim 
fields = args.fields
filename = args.filename 

if filename:
    fobj = open(filename,"r")
else:
    import sys 
    fobj = sys.stdin.readlines()


if isValid(fields):
    for line in fobj:
        columns = line.strip().split(delim)
        indexes = validIndexes(len(columns),fields)
        for index in indexes:
            print(columns[index],end=" ")
        print()
else:
    for line in fobj:
        print(line)



















#   python cut.py -d " " -f 1,2,3 records.txt 
#   python cut.py -d " " records.txt
#   python cut.py -d " " -f 1,2,3 

#   -f 1,2  ( valid )
#   -f 1,,,,,,,,,,,,,,,,,,,,,,,2 ( Invalid )
#   -f 35,12,2,                  ( Invalid )
#   -f ???35,37                  ( Invalid )
