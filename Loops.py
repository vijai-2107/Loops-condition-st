'''
Name = "Vijai"

for i in range(5):
    print(Name)

#forloop list

List = [1, 2, 3, 4, 5]

for num in List:
    print(num)

'''
#loop with condition statement 
# List = [10, 20, 50 , 60 ,30, 80, 40]

# for num in List:
#     if num > 20:
#         print(num)

#list with nested loop

List1 = ['Name','Age','Role'] 
List2 = ['Vijai',28,'Dev']

dict = {}

for i in range(len(List1)):
    dict[List1[i]] = List2[i]

print(dict)

dict = {'Name': 'Vijai', 'Age': 28, 'Role': 'Dev', 'Name1': "Vijai"}
print(dict)
