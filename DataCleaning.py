#Whitesapce cleanup
text = " Enginnering"
print(text.lstrip())


text = "Enginnering "
print(text.rstrip())


text = "  Enginnering   "
print(text.strip())

text = "####ABCHSGD######"
print(text.strip("#"))

text = "  Engineering"
print(len(text))
print(len(text.strip()))

nr_of_spaces = len(text) - len(text.strip())
is_clean = len(text) == len(text.strip())
print("nr_of_spaces", nr_of_spaces)
print("is my data clean ? =", is_clean)

