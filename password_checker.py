#First commit
import string

password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

if any(c.isupper() for c in password):
    score += 1

if any(c.islower() for c in password):
    score += 1

if any(c.isdigit() for c in password):
    score += 1

if any(c in string.punctuation for c in password):
    score += 1

print()

if score == 5:
    print("Strong Password")

elif score >=3:
    print("Medium Password")

else:
    print("Weak Password")