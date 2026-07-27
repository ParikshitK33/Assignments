import threading

def check_password(password):
    length_ok = len(password) >= 8
    upper = any(c.isupper() for c in password)
    lower = any(c.islower() for c in password)
    digit = any(c.isdigit() for c in password)
    special = any(not c.isalnum() for c in password)

    score = sum([length_ok, upper, lower, digit, special])

    if score == 5:
        result = "Strong"
    elif score >= 3:
        result = "Medium"
    else:
        result = "Weak"

    print(f"{password} -> {result}")


passwords = input("Enter passwords separated by commas: ").split(",")
passwords = [p.strip() for p in passwords]

threads = []
for pwd in passwords:
    t = threading.Thread(target=check_password, args=(pwd,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()