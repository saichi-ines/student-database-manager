import sqlite3

# Connexion à la base
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Création de la table
with open("schema.sql", "r") as file:
    cursor.executescript(file.read())

# Supprimer les anciennes données
cursor.execute("DELETE FROM students")
cursor.execute("DELETE FROM sqlite_sequence WHERE name='students'")
conn.commit()
print("Database initialized successfully.")
# Ajouter un étudiant
def add_student(name, age, speciality):
    cursor.execute("""
        INSERT INTO students (name, age, speciality)
        VALUES (?, ?, ?)
    """, (name, age, speciality))
    conn.commit()

# Afficher les étudiants
def get_students():
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\nListe des étudiants :")
    for student in students:
        print(student)

# Rechercher un étudiant
def find_student(name):
    cursor.execute("""
        SELECT * FROM students
        WHERE name = ?
    """, (name,))
    
    result = cursor.fetchall()

    print("\nRésultat de recherche :")
    for student in result:
        print(student)

# Modifier une spécialité
def update_speciality(student_id, speciality):
    cursor.execute("""
        UPDATE students
        SET speciality = ?
        WHERE id = ?
    """, (speciality, student_id))

    conn.commit()

# Supprimer un étudiant
def delete_student(student_id):
    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))

    conn.commit()

# TESTS
add_student("Ines", 21, "Data Engineering")
add_student("Sara", 22, "Cybersecurity")

get_students()

find_student("Ines")

update_speciality(1, "Backend Development")

get_students()

delete_student(2)

get_students()

conn.close()
