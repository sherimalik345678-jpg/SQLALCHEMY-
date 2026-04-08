from sqlalchemy import create_engine, Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
Base = declarative_base()
# ______________Association Table_____________________
student_course = Table(
    'student_course',
    Base.metadata,
    Column('student_id', Integer, ForeignKey('students.id')),
    Column('course_id', Integer, ForeignKey('courses.id'))
)
# ________________Student Table___________________
class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students",
        cascade="all, delete"
    )
# _______________Course Table_______________
class Course(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True)
    title = Column(String)

    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )
engine = create_engine('sqlite:///example.db', echo=True)
Session = sessionmaker(bind=engine)
session = Session()
Base.metadata.create_all(engine)
# _____________INSERT DATA_____________
s1 = Student(name="moaz")
s2 = Student(name="Shehrbano")

c1 = Course(title="Math")
c2 = Course(title="Physics")
c3 = Course(title="CS")
s1.courses.append(c1)
s1.courses.extend([c2, c3])

s2.courses.append(c2)

session.add_all([s1, s2])
session.commit()

print(" Data Inserted")
#  _________INNER JOIN_________________
print(" INNER JOIN")
result = session.query(Student).join(Student.courses).all()
for s in result:
    print(s.name)
# _______________LEFT JOIN______________
print("LEFT JOIN")
result = session.query(Student).outerjoin(Student.courses).all()
for s in result:
    print(s.name)
#_______________Right join___________
print(" RIGHT JOIN (simulated)")
result = session.query(Course).outerjoin(Course.students).all()
for c in result:
    print(c.title)
#______________FULL JOIN_______________
print(" FULL JOIN (simulated)")
left = session.query(Student).outerjoin(Student.courses)
right = session.query(Course).outerjoin(Course.students)

for item in left.all():
    print("Student:", item.name)
for item in right.all():
    print("Course:", item.title)
# ____________________CHAINING______________
print(" CHAINING (filter + order)")
result = session.query(Student)\
    .join(Student.courses)\
    .filter(Student.name == "moaz")\
    .order_by(Student.id.desc())\
    .all()

for s in result:
    print(s.name)
# ______________CASCADE DELETE___________
print(" DELETE Student moaz (cascade)")
student_delete = session.query(Student).filter_by(name="moaz").first()

if student_delete:
    session.delete(student_delete)
    session.commit()

print("Remaining Students:")
students = session.query(Student).all()
for s in students:
    print(s.name)