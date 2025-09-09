import tkinter as tk
from tkinter import ttk, messagebox
import json
import os


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1200x800")
        self.root.configure(bg='#1a0d2e')

        # Data storage
        self.students = []
        self.load_data()

        # Custom styles
        self.setup_styles()

        # Main frame with gradient effect
        self.main_frame = tk.Frame(root, bg='#1a0d2e')
        self.main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Create header
        self.create_header()

        # Create main content area
        self.create_main_content()

        # Load existing students
        self.refresh_student_list()

    def setup_styles(self):
        """Setup custom styles for ttk widgets"""
        style = ttk.Style()
        style.theme_use('clam')

        # Configure styles with gradient colors
        style.configure('Title.TLabel',
                        background='#1a0d2e',
                        foreground='#00ff88',
                        font=('Arial', 24, 'bold'))

        style.configure('Header.TLabel',
                        background='#2d1b4e',
                        foreground='#ffffff',
                        font=('Arial', 12, 'bold'))

        style.configure('Modern.TLabel',
                        background='#2d1b4e',
                        foreground='#e0e0e0',
                        font=('Arial', 10))

        style.configure('Modern.TEntry',
                        fieldbackground='#3d2b5e',
                        foreground='#ffffff',
                        borderwidth=2,
                        font=('Arial', 10))

        style.configure('Modern.TCombobox',
                        fieldbackground='#3d2b5e',
                        foreground='#ffffff',
                        font=('Arial', 10))

        style.configure('Green.TButton',
                        background='#00ff88',
                        foreground='#1a0d2e',
                        font=('Arial', 10, 'bold'),
                        borderwidth=0)

        style.configure('Purple.TButton',
                        background='#7c4dff',
                        foreground='#ffffff',
                        font=('Arial', 10, 'bold'),
                        borderwidth=0)

        style.configure('Red.TButton',
                        background='#ff4757',
                        foreground='#ffffff',
                        font=('Arial', 10, 'bold'),
                        borderwidth=0)

    def create_header(self):
        """Create the header section"""
        header_frame = tk.Frame(self.main_frame, bg='#1a0d2e', height=80)
        header_frame.pack(fill='x', pady=(0, 20))
        header_frame.pack_propagate(False)

        # Gradient effect frame
        gradient_frame = tk.Frame(header_frame, bg='#2d1b4e', relief='raised', bd=2)
        gradient_frame.pack(fill='both', expand=True)

        title_label = ttk.Label(gradient_frame,
                                text="SMS - Student Management System",
                                style='Title.TLabel')
        title_label.pack(pady=10)

        developer_label = ttk.Label(gradient_frame,
                                    text="Developed by Siddiqa",
                                    style='Header.TLabel')
        developer_label.pack()

    def create_main_content(self):
        """Create the main content area with form and list"""
        # Create paned window for split layout
        paned_window = ttk.PanedWindow(self.main_frame, orient='horizontal')
        paned_window.pack(fill='both', expand=True)

        # Left panel for form
        self.create_form_panel(paned_window)

        # Right panel for student list
        self.create_list_panel(paned_window)

    def create_form_panel(self, parent):
        """Create the student form panel"""
        form_frame = tk.Frame(parent, bg='#2d1b4e', relief='raised', bd=2)
        parent.add(form_frame, weight=2)

        # Form title
        title_frame = tk.Frame(form_frame, bg='#2d1b4e')
        title_frame.pack(fill='x', padx=20, pady=10)

        form_title = ttk.Label(title_frame,
                               text="Student Information",
                               style='Header.TLabel')
        form_title.pack()

        # Form fields
        fields_frame = tk.Frame(form_frame, bg='#2d1b4e')
        fields_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Student ID
        self.create_field(fields_frame, "Student ID:", "student_id", row=0)

        # Name
        self.create_field(fields_frame, "Name:", "name", row=1)

        # Course (dropdown)
        self.create_dropdown_field(fields_frame, "Course:", "course",
                                   ["Graphic Design", "AI", "Ethical Hacking", "Web Development"], row=2)

        # Mode (dropdown)
        self.create_dropdown_field(fields_frame, "Mode:", "mode",
                                   ["Online", "Physical"], row=3)

        # Institute
        self.create_field(fields_frame, "Institute:", "institute", row=4)

        # Duration (dropdown)
        self.create_dropdown_field(fields_frame, "Duration:", "duration",
                                   ["3 months", "6 months"], row=5)

        # Fee (dropdown)
        self.create_dropdown_field(fields_frame, "Fee:", "fee",
                                   ["20000", "30000"], row=6)

        # Time of Class (dropdown)
        self.create_dropdown_field(fields_frame, "Time of Class:", "time_class",
                                   ["Morning", "Evening"], row=7)

        # Buttons
        self.create_buttons(fields_frame)

    def create_field(self, parent, label_text, var_name, row):
        """Create a form field with label and entry"""
        ttk.Label(parent, text=label_text, style='Modern.TLabel').grid(
            row=row, column=0, sticky='w', padx=(0, 10), pady=5)

        entry = ttk.Entry(parent, style='Modern.TEntry', width=25)
        entry.grid(row=row, column=1, sticky='ew', pady=5)
        setattr(self, var_name, entry)

        parent.grid_columnconfigure(1, weight=1)

    def create_dropdown_field(self, parent, label_text, var_name, values, row):
        """Create a dropdown field with label and combobox"""
        ttk.Label(parent, text=label_text, style='Modern.TLabel').grid(
            row=row, column=0, sticky='w', padx=(0, 10), pady=5)

        combo = ttk.Combobox(parent, values=values, style='Modern.TCombobox',
                             state='readonly', width=23)
        combo.grid(row=row, column=1, sticky='ew', pady=5)
        setattr(self, var_name, combo)

    def create_buttons(self, parent):
        """Create action buttons"""
        button_frame = tk.Frame(parent, bg='#2d1b4e')
        button_frame.grid(row=8, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="Add Student",
                   style='Green.TButton', command=self.add_student).pack(side='left', padx=5)

        ttk.Button(button_frame, text="Update Student",
                   style='Purple.TButton', command=self.update_student).pack(side='left', padx=5)

        ttk.Button(button_frame, text="Clear Form",
                   style='Purple.TButton', command=self.clear_form).pack(side='left', padx=5)

    def create_list_panel(self, parent):
        """Create the student list panel"""
        list_frame = tk.Frame(parent, bg='#2d1b4e', relief='raised', bd=2)
        parent.add(list_frame, weight=3)

        # List title
        title_frame = tk.Frame(list_frame, bg='#2d1b4e')
        title_frame.pack(fill='x', padx=20, pady=10)

        list_title = ttk.Label(title_frame,
                               text="Student List",
                               style='Header.TLabel')
        list_title.pack(side='left')

        # Delete button
        ttk.Button(title_frame, text="Delete Selected",
                   style='Red.TButton', command=self.delete_student).pack(side='right')

        # Treeview for student list
        tree_frame = tk.Frame(list_frame, bg='#2d1b4e')
        tree_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Configure treeview style
        style = ttk.Style()
        style.configure("Treeview",
                        background="#3d2b5e",
                        foreground="white",
                        rowheight=25,
                        fieldbackground="#3d2b5e")
        style.configure("Treeview.Heading",
                        background="#7c4dff",
                        foreground="white",
                        relief="flat")
        style.map("Treeview",
                  background=[('selected', '#00ff88')])

        # Create treeview
        columns = ("ID", "Name", "Course", "Mode", "Institute", "Duration", "Fee", "Time")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)

        # Configure columns
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=100, minwidth=80)

        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        # Bind double-click to edit
        self.tree.bind('<Double-1>', self.on_item_double_click)

    def add_student(self):
        """Add a new student"""
        student_data = self.get_form_data()
        if not student_data:
            return

        # Check if student ID already exists
        if any(s['student_id'] == student_data['student_id'] for s in self.students):
            messagebox.showerror("Error", "Student ID already exists!")
            return

        self.students.append(student_data)
        self.save_data()
        self.refresh_student_list()
        self.clear_form()
        messagebox.showinfo("Success", "Student added successfully!")

    def update_student(self):
        """Update an existing student"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a student to update!")
            return

        student_data = self.get_form_data()
        if not student_data:
            return

        # Find and update student
        student_id = self.tree.item(selected_item[0])['values'][0]
        for i, student in enumerate(self.students):
            if student['student_id'] == student_id:
                self.students[i] = student_data
                break

        self.save_data()
        self.refresh_student_list()
        self.clear_form()
        messagebox.showinfo("Success", "Student updated successfully!")

    def delete_student(self):
        """Delete selected student"""
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a student to delete!")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this student?"):
            student_id = self.tree.item(selected_item[0])['values'][0]
            self.students = [s for s in self.students if s['student_id'] != student_id]
            self.save_data()
            self.refresh_student_list()
            messagebox.showinfo("Success", "Student deleted successfully!")

    def get_form_data(self):
        """Get data from form fields"""
        data = {
            'student_id': self.student_id.get().strip(),
            'name': self.name.get().strip(),
            'course': self.course.get(),
            'mode': self.mode.get(),
            'institute': self.institute.get().strip(),
            'duration': self.duration.get(),
            'fee': self.fee.get(),
            'time_class': self.time_class.get()
        }

        # Validate required fields
        for key, value in data.items():
            if not value:
                messagebox.showerror("Error", f"Please fill in the {key.replace('_', ' ').title()} field!")
                return None

        return data

    def clear_form(self):
        """Clear all form fields"""
        self.student_id.delete(0, tk.END)
        self.name.delete(0, tk.END)
        self.course.set('')
        self.mode.set('')
        self.institute.delete(0, tk.END)
        self.duration.set('')
        self.fee.set('')
        self.time_class.set('')

    def on_item_double_click(self, event):
        """Handle double-click on tree item"""
        selected_item = self.tree.selection()
        if selected_item:
            values = self.tree.item(selected_item[0])['values']
            self.student_id.delete(0, tk.END)
            self.student_id.insert(0, values[0])
            self.name.delete(0, tk.END)
            self.name.insert(0, values[1])
            self.course.set(values[2])
            self.mode.set(values[3])
            self.institute.delete(0, tk.END)
            self.institute.insert(0, values[4])
            self.duration.set(values[5])
            self.fee.set(values[6])
            self.time_class.set(values[7])

    def refresh_student_list(self):
        """Refresh the student list display"""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for student in self.students:
            self.tree.insert('', 'end', values=(
                student['student_id'],
                student['name'],
                student['course'],
                student['mode'],
                student['institute'],
                student['duration'],
                student['fee'],
                student['time_class']
            ))

    def save_data(self):
        """Save student data to file"""
        try:
            with open('students.json', 'w') as f:
                json.dump(self.students, f, indent=2)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save data: {str(e)}")

    def load_data(self):
        """Load student data from file"""
        try:
            if os.path.exists('students.json'):
                with open('students.json', 'r') as f:
                    self.students = json.load(f)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load data: {str(e)}")
            self.students = []


def main():
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()


if __name__ == "__main__":
    main()