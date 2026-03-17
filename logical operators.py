# Logical operators
print(3<1 and 5<4)
print(3 > 1 and 5 > 4)

print(3 > 1 or 5 < 4)
print(3 < 1 or 5 < 4)

#Checks if the system is under pressure
cpu_usage = 80
memory_usage = 50
print(cpu_usage > 90 or memory_usage > 80)

#checking user credentials before login
email = True
password = True
print(email and password)

# #Not operator
print(not 3>2)
print(not True)
print(not False)
print(not not False)

#Allow access only if the user is logged in
#or they are a guest
#but they must not be banned

is_logged_in = True
is_guest = False
is_banned = True
print((is_logged_in or is_guest) and not is_banned)
