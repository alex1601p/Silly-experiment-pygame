import json

with open('skills.json','r') as file :
    skills = json.load(file)
number = 2
turn = chr(number + 48)
x,y,z = skills["ally" + turn]

print(type(z))


