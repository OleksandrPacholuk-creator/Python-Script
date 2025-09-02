age = 25
temperature = 36.6
user_name = "Олександр"
is_active = True
shopping_list = ["хліб", "молоко", "яйця"]
coordinates = (50.4501, 30.5234)  # Київ
unique_numbers = {1, 2, 3, 4, 5}
student = {"name": "Іван", "age": 20, "grade": "A"}
result = None
data_bytes = b"Hello"
variables = [age, temperature, user_name, is_active, shopping_list,
             coordinates, unique_numbers, student, result, data_bytes]

for var in variables:
    print(f"Значення: {var} | Тип: {type(var)}")