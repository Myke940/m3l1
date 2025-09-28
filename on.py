import sqlite3

db = sqlite3.connect('uni.db')
cursor = db.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS students (

               id INTEGER PRIMARY KEY,
               name VARCHAR,
               age INTEGER,
               magior VARCHAR


               
               );''')

cursor.execute('''CREATE TABLE IF NOT EXISTS courses (
               id INTEGER PRIMARY KEY,
               name TEXT,
               teacher TEXT
               
               
               
               
               );''')


cursor.execute('''CREATE TABLE IF NOT EXISTS studentcourse (
               id INTEGER PRIMARY KEY,
               idstudent INTEGER,
               idcourse INTEGER,
               FOREIGN KEY (idstudent) REFERENCES students (id),
               FOREIGN KEY (idcourse) REFERENCES courses (id)
               
               );''')



while True:
    print("\n1. Додати нового студента")
    print("2. Додати новий курс")
    print("3. Показати список студентів")
    print("4. Показати список курсів")
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")

    choice = input ("Оберіть опцію (1-7): ")

    if choice == "1":
        q = str(input('name'))
        w = int(input('age'))
        e = str(input('what kind of student'))
        cursor.execute('''INSERT INTO students (name, age, magior) VALUES (?,?,?)''', (q, w, e))
        db.commit()
    # Додавання нового студента

    elif choice == "2":
        q = str(input('teacher name'))
        w = str(input('course name'))
        cursor.execute('''INSERT INTO courses (name, teacher) VALUES (?,?)''', (w, q))
        db.commit()
    # Додавання нового курсу

    elif choice == "3":
        cursor.execute('''SELECT * FROM students''')
        res = cursor.fetchall()
        print(res)
    # Показати список студентів

    elif choice == "4":
        cursor.execute('''SELECT * FROM courses''')
        rese = cursor.fetchall()
        print(rese)
    # Показати список курсів

    elif choice == "5":
        y = str(input('student'))
        x = str(input('course'))
        cursor.execute('''SELECT id FROM students WHERE name = ?''',(y,))
        stuid = cursor.fetchone() 
        cursor.execute('''SELECT id FROM courses WHERE name = ?''',(x,))
        courid = cursor.fetchone() 
        print(stuid)
        print(courid)
        if not stuid:
            print("student doesn't exist")
        elif not courid:
            print("course not found")
        else:
            cursor.execute('''INSERT INTO studentcourse (idstudent, idcourse) VALUES (?,?)''', (stuid[0], courid[0]))
            db.commit()
    # Зареєструвати студента на курс

    elif choice == "6":
        i = int(input('wich course?'))
        cursor.execute('''SELECT idstudent FROM studentcourse WHERE idcourse = ?''', (i,))
        s = cursor.fetchall()
        print(s)
    # Показати студентів на конкретному курсі

    elif choice == "7":
        break

    else:
        print ("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")