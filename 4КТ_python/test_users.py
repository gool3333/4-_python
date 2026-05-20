from users import User, SuperUser

# Создание пользователей
user1 = User('Paul McCartney', 'paul', '1234', 3)
user2 = User('George Harrison', 'george', '5678', 2)
user3 = User('Richard Starkey', 'ringo', '8523', 3)
admin = SuperUser('John Lennon', 'john', '0000', 'admin', 5)

# Тест 1: Вывод информации
print("Тест 1: Вывод информации")
user1.show_info()
admin.show_info()
print()

# Тест 2: Подсчет пользователей
print("Тест 2: Подсчет пользователей")
users = User.count
admins = SuperUser.count
print(f'Всего обычных пользователей: {users}')
print(f'Всего супер-пользователей: {admins}')
print()

# Тест 3: Сравнение пользователей
print("Тест 3: Сравнение пользователей")
print(user1 < user2)
print(admin > user3)
print(user1 == user3)
print()

# Тест 4: Работа со свойствами
print("Тест 4: Работа со свойствами")
user3.name = 'Ringo Star'
user1.password = 'Pa$$w0rd'

print(user3.name)
print(user2.password)
print(user2.login)

user2.login = 'geo'

try:
    print(user1.grade)
except AttributeError:
    pass

try:
    admin.grade = 10
except AttributeError:
    pass