# Transformation
price = "12456,89"
print(price.replace("," , "."))  

phone = "156-6783-736"
print(phone.replace("-" , "/"))

phone = "156-6783-736"
print(phone.replace("-" , ""))

price = "$1,299.99"
print(price.replace("$" , ""). replace("," , ""))

# Concatination
first_name = "Khushi"
last_name = "Kaur"
full_name = first_name + " " + last_name
print(full_name)

folder = "C:/Users/khushi"
file = "report.csv"
full_file_path = folder + "/" + file
print(full_file_path)