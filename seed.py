"""Insert the sample students if their email addresses are not already present."""
from main import Base, SessionLocal, Student, engine

SAMPLE_STUDENTS = [
    {"name": "Aarav Sharma", "email": "aarav@example.com", "course": "Computer Science", "age": 20},
    {"name": "Ananya Verma", "email": "ananya@example.com", "course": "Artificial Intelligence", "age": 21},
    {"name": "Rohan Singh", "email": "rohan@example.com", "course": "Data Science", "age": 22},
]

Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    added = 0
    for item in SAMPLE_STUDENTS:
        exists = db.query(Student).filter(Student.email == item["email"]).first()
        if not exists:
            db.add(Student(**item))
            added += 1
    db.commit()
    print(f"Sample data ready. Added {added} student(s).")
