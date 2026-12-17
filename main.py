READ = 1
WRITE = 2
DELETE = 4
ADMIN = 8

permissions = READ | WRITE

print("Початкові права:", format(permissions, "04b"))

print("Має право читання:", bool(permissions & READ))

permissions = permissions | DELETE
print("Після додавання DELETE:", format(permissions, "04b"))

permissions = permissions & ~WRITE
print("Після скидання WRITE:", format(permissions, "04b"))

permissions = permissions ^ ADMIN
print("Після перемикання ADMIN:", format(permissions, "04b"))

print("READ:", bool(permissions & READ))
print("WRITE:", bool(permissions & WRITE))
print("DELETE:", bool(permissions & DELETE))
print("ADMIN:", bool(permissions & ADMIN))