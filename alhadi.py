import random, string

print("================================")
print("      Alhadihackerz Tool")
print("   Password Generator - 20")
print("================================")

chars = string.ascii_letters + string.digits + "!@#$%"

with open("alhadi_passwords.txt", "w") as f:
    f.write("Alhadihackerz - 20 Passwords\n")
    f.write("============================\n")
    for i in range(1, 21):
        password = ''.join(random.choice(chars) for _ in range(16))
        print(i, "-", password)
        f.write(f"{i} - {password}\n")

print("================================")
print("Done! Saved in alhadi_passwords.txt")
