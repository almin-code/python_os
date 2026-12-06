from faker import Faker
import random
from datetime import date
from db import connection

faker = Faker()

genres = ["Mystery", "Adventure", "Fantasy"]
Adjectives = ["Dark", "Forbidden", "Mysterious", "Hidden"]
nouns = ["Secret", "Kingdom", "Journey", "Love", "Shadow"]

genre = random.choice(genres)
noun = random.choice(nouns)
adjectives = random.choice(Adjectives)
random_name = faker.name()
date_of_birth = faker.date_between(
    start_date=date(1960, 1, 1),
    end_date=date(2005, 5, 5)
)

def generate_book():
    book_name = f"{adjectives} {noun}: A {genre} story by {random_name}"
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO books (name, category, author) VALUES (%s, %s, %s)",
            (book_name, genre, random_name)
        )

        connection.commit()
        print("Book added...")

def generate_user():
    with connection.cursor() as cursor:
        cursor.execute(
            "INSERT INTO users (name, dob) VALUES (%s, %s)",
            (random_name, date_of_birth)
        )
        connection.commit()
        print("User added...")

generate_user()
generate_book()
connection.close()