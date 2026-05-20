class User:
    """Класс обычного пользователя"""
    count = 0  # атрибут класса для подсчета пользователей
    
    def __init__(self, name, login, password, grade):
        self._name = name
        self._login = login
        self._password = password
        self._grade = grade
        User.count += 1  # увеличиваем счетчик при создании
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value
    
    @property
    def login(self):
        return self._login
    
    @login.setter
    def login(self, value):
        print("Невозможно изменить логин!")
    
    @property
    def password(self):
        return "*" * len(self._password)
    
    @password.setter
    def password(self, value):
        self._password = value
    
    def show_info(self):
        """Вывод информации о пользователе"""
        print(f"Name: {self._name}, Login: {self._login}")
    
    def __lt__(self, other):
        """Сравнение: меньше"""
        return self._grade < other._grade
    
    def __gt__(self, other):
        """Сравнение: больше"""
        return self._grade > other._grade
    
    def __eq__(self, other):
        """Сравнение: равно"""
        return self._grade == other._grade
    
    def __getattr__(self, name):
        """Обработка несуществующих атрибутов"""
        print("Неизвестное свойство grade")
        raise AttributeError(f"'User' object has no attribute '{name}'")


class SuperUser(User):
    """Класс супер-пользователя"""
    count = 0  # атрибут класса для подсчета супер-пользователей
    
    def __init__(self, name, login, password, role, grade):
        User.count -= 1  # Уменьшаем счетчик User, так как SuperUser не обычный пользователь
        super().__init__(name, login, password, grade)
        self._role = role
        SuperUser.count += 1  # увеличиваем счетчик супер-пользователей
    
    @property
    def role(self):
        return self._role
    
    @role.setter
    def role(self, value):
        self._role = value
    
    def show_info(self):
        """Вывод информации о супер-пользователе"""
        print(f"Name: {self._name}, Login: {self._login}")