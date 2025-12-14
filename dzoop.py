class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating
    def show_info(self):
        print(f"Фільм: {self.title}, Рік: {self.year}, Рейтинг: {self.rating}")
m = Movie("Inception", 2010, 8.8)
m.show_info()
# тут я не знаю чи правильно зробив 11 рядок



class Player:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score
    def add_score(self, points):
        self.score += points
    def show_score(self):
        print(f"Гравець {self.name}, бали: {self.score}")
p = Player("Олег")
p.add_score(10)
p.add_score(5)
p.show_score()






class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    def get_description(self):
        return f"{self.title} — {self.author} ({self.pages} сторінок)"
b = Book("Кобзар", "Тарас Шевченко", 352)
print(b.get_description())






class Counter:
    def __init__(self, value):
        self.value = value

    def increase(self):
        self.value += 1

    def decrease(self):
        self.value -= 1

    def reset(self):
        self.value = 0

c = Counter(10)
c.increase()
c.increase()
c.decrease()
print("Значення:", c.value)
c.reset()
print("Після скидання:", c.value)





class Course:
    def __init__(self, name):
        self.name = name
        self.students = []
    def add_student(self, student_name):
        self.students.append(student_name)
    def show_students(self):
        print(f"Курс: {self.name}")
        for student in self.students:
            print("-", student)
course = Course("Python")
course.add_student("Іван")
course.add_student("Олена")
course.add_student("Марія")
course.show_students()


# рядок 82 до 86 у чата джпт спитав 