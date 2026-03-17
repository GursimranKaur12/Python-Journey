#Turn the messy string into a clean summary with name, role,and age
# "968-Maria,  (D@t@ Engineer) ;; 27y  "
# convert it into:- name :maria | role : data engineer | age:27

content = ("968-Maria,  (D@t@ Engineer) ;; 27y  ")
print(content.replace("968-", "name:").replace("@", "a").replace(";;", ",age:"))
