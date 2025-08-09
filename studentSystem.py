def print_student(student: dict):
    print(student)

def addStudent(students_dict, id, student_info):
    students_dict[id] = student_info

def removeStudent(students_dict, id):
    students_dict.pop(id)

def find_students_by_course(students_dict, course):
    for student_info in students_dict.values():
        if student_info.get("курс") == course:
            print(student_info)

def findAverageGradeOfEveryStudent(students_dict):
    result = {}
    for student_id, student_info in students_dict.items():
        listOfGrades = student_info["оценки"]
        averageGrade = sum(listOfGrades) / len(listOfGrades)
        result[student_info["имя"]] = averageGrade
    return result

student1 = {
    "имя": "Иван",
    "фамилия": "Петров",
    "возраст": 20,
    "курс": 3,
    "специальность": "Информатика",
    "оценки": [4, 5, 4, 3, 5]
}

student2 = {
    "имя": "Никита",
    "фамилия": "Краснов",
    "возраст": 19,
    "курс": 2,
    "специальность": "Экономика",
    "оценки": [5, 3, 4, 5, 4]
}

student3 = {
    "имя": "Николай",
    "фамилия": "Поликарпов",
    "возраст": 18,
    "курс": 2,
    "специальность": "Компьютерная безопасность",
    "оценки": [5, 5, 4, 3, 4]
}






students = {
    "CT0001": {
        "имя": "Иван",
        "фамилия": "Петров",
        "возраст": 20,
        "курс": 3,
        "специальность": "Информатика",
        "оценки": [4, 5, 4, 3, 5]
    },
    "CT0002": {
        "имя": "Никита",
        "фамилия": "Краснов",
        "возраст": 19,
        "курс": 2,
        "специальность": "Экономика",
        "оценки": [5, 3, 4, 5, 4]
    },

    "CT0003": {
        "имя": "Николай",
        "фамилия": "Поликарпов",
        "возраст": 18,
        "курс": 2,
        "специальность": "Компьютерная безопасность",
        "оценки": [5, 5, 4, 3, 4]
    }
}

#print(students)


addStudent(students, "CT0102", {
        "имя": "Матвей",
        "фамилия": "Капишников",
        "возраст": 18,
        "курс": 2,
        "специальность": "Компьютерная безопасность",
        "оценки": [5, 5, 4, 3, 5]
})
#print(students)


studentIdThatWillBeRemoved = input("Введи ID студента которого надо удалить: ")
removeStudent(students, studentIdThatWillBeRemoved)
#print(students)

print("Студенты которые на втором курсе: ")
find_students_by_course(students, 2)


averageGradeOfEveryStudent = findAverageGradeOfEveryStudent(students)
print("Средняя оценка каждого студента: ", averageGradeOfEveryStudent)

