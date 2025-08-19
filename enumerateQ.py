# mülakat sorusu çift indexte yer alan öğrencileri bir listeye tek olanları başka bir listeye alınız

students = ["John", "Mark", "Venessa", "Maria"]
 
def divide_students(students):
    groups = [[], []]
    for index,student in enumerate(students):
        if index % 2 == 0:
            groups[0].append(student)   
        else:
            groups[1].append(student)
    print(groups)        
    return groups

st = divide_students(students)
print(st)