def student_info_analyzer():
    print(" Student Information ")

    name = input("Enter your name: ") 
    age = int(input("Enter your age: "))  
    height = float(input("Enter your height : "))  
    is_active = bool(int(input("Are you currently enrolled? (1 for Yes, 0 for No): ")))  

    # String methods
    upper_name = name.upper()
    replaced_name = name.replace("a", "@")
    name_count = name.count("a")

    # Integer methods 
    age_bit_length = age.bit_length()
    age_conjugate = age.conjugate()
    age_to_bytes = age.to_bytes(2, 'big', signed=True)

    # Float methods
    height_as_int = int(height)  
    float_is_integer = height.is_integer()
    float_hex = height.hex()

    # List
    subjects = ["Math", "Science", "English"]
    subjects.append("History")
    subjects.extend(["PE", "Music"])
    subjects.reverse()

    # Tuple
    grades = (85, 90, 95, 100)
    grade_index = grades.index(90)
    grade_count = grades.count(95)
    tuple_length = len(grades)

    # Set
    activities = {"Football", "Chess", "Debate"}
    activities.add("Drama")
    activities.discard("Debate")
    union_activities = activities.union({"Music", "Art"})

    # Dictionary
    student_dict = {
        "name": name,
        "age": age,
        "height": height,
        "is_active": is_active,
    }
    dict_keys = student_dict.keys()
    dict_values = student_dict.values()
    dict_items = student_dict.items()

    print("\n===== Student Info =====")
    print(f"Name (upper): {upper_name}, replaced: {replaced_name}, 'a' count: {name_count}")
    print(f"Age: {age}, bit_length: {age_bit_length}, conjugate: {age_conjugate}, bytes: {age_to_bytes}")
    print(f"Height: {height}m, as int: {height_as_int}, is_integer: {float_is_integer}, hex: {float_hex}")
    print(f"Subjects: {subjects}")
    print(f"Grades: {grades}, index of 90: {grade_index}, count of 95: {grade_count}, length: {tuple_length}")
    print(f"Activities: {activities}, Union with extras: {union_activities}")
    print(f"Dictionary: {student_dict}, Keys: {dict_keys}, Values: {dict_values}, Items: {dict_items}")
    print(f"Enrolled Status: {is_active}")

student_info_analyzer()
