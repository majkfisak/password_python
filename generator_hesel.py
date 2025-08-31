import random
import string

# uživatel zadá délku hesla
delka = int(input("Zadej délku hesla: "))

# použijeme písmena, čísla a speciální znaky
znaky = string.ascii_letters + string.digits + string.punctuation

# vygenerujeme heslo
heslo = "".join(random.choice(znaky) for _ in range(delka))

print("Vygenerované heslo:", heslo)