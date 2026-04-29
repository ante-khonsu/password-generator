import random
import string

while True:
    try:
        n = int(input("Enter the length of your password: "))
        if n < 8:
            print("Password must be at least 8 characters!")
        else:
            break
    except ValueError:
        print("Please enter a valid number!")

password=[]

password.append(random.choice(string.ascii_lowercase))
password.append(random.choice(string.ascii_uppercase))
password.append(random.choice(string.digits))
password.append(random.choice(string.punctuation))

allchar=string.ascii_lowercase+string.ascii_uppercase+string.digits+string.punctuation

for i in range(n-4):
    password.append(random.choice(allchar))

random.shuffle(password)

print("".join(password))





