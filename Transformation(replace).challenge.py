# convert the messy phone number into a clean number format with digits
# "+49 (176) 123-4567"

number = " +49 (176) 123-4567"
print(number.replace("+", "00").replace(" ", ""). replace(" ", ""). replace("-", ""). replace("()" , ""))