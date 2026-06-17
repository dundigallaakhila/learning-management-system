# Simple Learning Management System (LMS)

class LMS:
    def __init__(self):
        self.students = {}   # {id: name}
        self.courses = {}    # {id: course_name}
        self.enrollments = {}  # {student_id: [course_ids]}

    def add_student(self):
        sid = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        self.students[sid] = name
        print("✅ Student added successfully!\n")

    def add_course(self):
        cid = input("Enter Course ID: ")
        cname = input("Enter Course Name: ")
        self.courses[cid] = cname
        print("✅ Course added successfully!\n")

    def enroll_student(self):
        sid = input("Enter Student ID: ")
        cid = input("Enter Course ID: ")

        if sid not in self.students:
            print("❌ Student not found!\n")
            return

        if cid not in self.courses:
            print("❌ Course not found!\n")
            return

        if sid not in self.enrollments:
            self.enrollments[sid] = []

        self.enrollments[sid].append(cid)
        print("✅ Student enrolled successfully!\n")

    def view_students(self):
        print("\n📚 Students List:")
        for sid, name in self.students.items():
            print(f"{sid} - {name}")
        print()

    def view_courses(self):
        print("\n📖 Courses List:")
        for cid, cname in self.courses.items():
            print(f"{cid} - {cname}")
        print()

    def view_enrollments(self):
        print("\n📝 Enrollments:")
        for sid, course_ids in self.enrollments.items():
            print(f"{self.students[sid]} enrolled in:")
            for cid in course_ids:
                print(f"   - {self.courses[cid]}")
        print()


def main():
    lms = LMS()

    while True:
        print("===== LMS MENU =====")
        print("1. Add Student")
        print("2. Add Course")
        print("3. Enroll Student")
        print("4. View Students")
        print("5. View Courses")
        print("6. View Enrollments")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            lms.add_student()
        elif choice == '2':
            lms.add_course()
        elif choice == '3':
            lms.enroll_student()
        elif choice == '4':
            lms.view_students()
        elif choice == '5':
            lms.view_courses()
        elif choice == '6':
            lms.view_enrollments()
        elif choice == '7':
            print("👋 Exiting...")
            break
        else:
            print("❌ Invalid choice!\n")


if __name__ == "__main__":
    main()