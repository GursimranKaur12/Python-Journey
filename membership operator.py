print ("f" not in "python")
print ("f" in "python")
print(3 in [1, 2, 3])
print(3 not in [1, 2, 4])

# Validate that the domain is not on the banned list
domains = "spam.com"
banned_domains = ["spam.com", "fake.org", "bot.net"]
print(domains not in banned_domains)

domains = "gmail.com"
banned_domains = ["spam.com", "fake.org", "bot.net"]
print(domains not in banned_domains)
