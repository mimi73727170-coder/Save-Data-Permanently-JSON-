import json 
student_data = {
    "Mimi" : 50,
    "Mini" : 80,
}
with open ("program.json","w") as file :
    json.dump(student_data,file)

with open ("program.json","r") as file :
    data = json.load(file)
print(data)

student_progress = {
    "Python" : 70,
    "Presentation" : 40,
    "English" : 60
}
with open ("program.json","w") as file :
    json.dump(student_progress,file)

with open ("program.json","r") as file :
    data = json.load(file)
print(data)