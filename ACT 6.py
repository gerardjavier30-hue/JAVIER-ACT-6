import tkinter as tk
from tkinter import messagebox, scrolledtext

class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("500x500")

        self.students = []

        # Labels and Entries
        labels = ["Name", "Student ID", "Course"]

        self.fields = {}

        for i, label in enumerate(labels):
            tk.Label(root, text=label).grid(row=i, column=0, padx=10, pady=5)

            entry = tk.Entry(root, width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)

            self.fields[label] = entry

        # Buttons
        tk.Button(root, text="Add Student", command=self.add_student).grid(row=4, column=0, pady=10)

        tk.Button(root, text="Delete Last", command=self.delete_last_student).grid(row=4, column=1, pady=10)

        tk.Button(root, text="Clear Fields", command=self.clear_fields).grid(row=5, column=0, columnspan=2)

        # Text Area
        self.text_area = scrolledtext.ScrolledText(root, width=55, height=15)
        self.text_area.grid(row=6, column=0, columnspan=2, padx=10, pady=10)

    # Add Student
    def add_student(self):

        name = self.fields["Name"].get()
        student_id = self.fields["Student ID"].get()
        course = self.fields["Course"].get()

        if name == "" or student_id == "" or course == "":
            messagebox.showerror("Error", "Fill all fields")
            return

        student = {
            "name": name,
            "id": student_id,
            "course": course
        }

        self.students.append(student)

        self.display_students()
        self.clear_fields()

        messagebox.showinfo("Success", "Student Added!")

    # Display Students
    def display_students(self):

        self.text_area.delete(1.0, tk.END)

        if not self.students:
            self.text_area.insert(tk.END, "No student records.\n")

        else:
            for index, student in enumerate(self.students, start=1):

                info = (
                    f"Student #{index}\n"
                    f"Name: {student['name']}\n"
                    f"ID: {student['id']}\n"
                    f"Course: {student['course']}\n"
                    f"{'-'*30}\n"
                )

                self.text_area.insert(tk.END, info)

    # Clear Fields
    def clear_fields(self):

        for entry in self.fields.values():
            entry.delete(0, tk.END)

    # Delete Last Student
    def delete_last_student(self):

        if not self.students:
            messagebox.showwarning("Warning", "No student to delete")
            return

        removed_student = self.students.pop()

        self.display_students()

        messagebox.showinfo(
            "Deleted",
            f"{removed_student['name']} deleted"
        )


# Run Program
root = tk.Tk()
app = StudentManagementSystem(root)
root.mainloop()
