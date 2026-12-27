# nested dictionary
# dictionary inside dictionary
student_infor1 = {
    "name": "AVS",
    "age": 25,
    "address": {
        "home_address": "Beermguda",
        "office_address": "Madhapur"
    }
}
student_infor2 = {
    "name": "Satya",
    "age": 30,
    "address": {
        "home_address": "KPHB",
        "office_address": "Biodiversity"
    }
}

student_list = [student_infor1,student_infor2]
print(student_list)
print(student_list[1])
print(student_list[0]["name"])