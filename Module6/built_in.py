import os #operting system
import json #javascript object notation
import datatime # ka te beje me daten dhe kohen
import re #regular expression
#paketa te gatshme ne python

print(os.path.isfile('./module1.py'))
for item in os.listdir('./'):
    if os.path.isfile(f'./{item}'):
        print(item)

print(data.time.date.isoweekday(datatime.date.today()))
# print(re.match('[a-zA-Z0-9]','Soteshtedite e marte!'))
print(re.search('[a-zA-Z0-9]','S oteshtedite e marte!').group())
