import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from student import Student

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("900x550")
        
        # Initialize Database OOP object
        self.db = Database()
        
        self.setup_ui()
        self.refresh_table()
        
    def setup_ui(self):
        """Sets up the TKinter graphical interface layouts and widgets."""
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Treeview', font=('Helvetica', 10), rowheight=25)
        style.configure('Treeview.Heading', font=('Helvetica', 11, 'bold'))
        
        # Main Frame
        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Header
        title_lbl = ttk.Label(main_frame, text="🏫 Student Management System", font=("Helvetica", 22, "bold"))
        title_lbl.pack(pady=(0, 20))
        
        # Content frame splits into Left (Form) and Right (Table)
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # -----------------------------------------
        # LEFT PANEL: Forms & Actions
        # -----------------------------------------
        left_panel = ttk.LabelFrame(content_frame, text="📋 Manage Record", padding=15)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        
        # ID Box (Read-only, populated when modifying existing)
        self.id_var = tk.StringVar()
        ttk.Label(left_panel, text="Student ID:").grid(row=0, column=0, sticky=tk.W, pady=8)
        ttk.Entry(left_panel, textvariable=self.id_var, state='readonly', width=8).grid(row=0, column=1, sticky=tk.W, pady=8)
        
        # Name
        self.name_var = tk.StringVar()
        ttk.Label(left_panel, text="Full Name:").grid(row=1, column=0, sticky=tk.W, pady=8)
        ttk.Entry(left_panel, textvariable=self.name_var, width=22).grid(row=1, column=1, pady=8)
        
        # Marks
        self.math_var = tk.StringVar()
        ttk.Label(left_panel, text="Math Marks:").grid(row=2, column=0, sticky=tk.W, pady=8)
        ttk.Entry(left_panel, textvariable=self.math_var, width=22).grid(row=2, column=1, pady=8)
        
        self.sci_var = tk.StringVar()
        ttk.Label(left_panel, text="Science Marks:").grid(row=3, column=0, sticky=tk.W, pady=8)
        ttk.Entry(left_panel, textvariable=self.sci_var, width=22).grid(row=3, column=1, pady=8)
        
        self.eng_var = tk.StringVar()
        ttk.Label(left_panel, text="English Marks:").grid(row=4, column=0, sticky=tk.W, pady=8)
        ttk.Entry(left_panel, textvariable=self.eng_var, width=22).grid(row=4, column=1, pady=8)
        
        # Action Buttons
        btn_frame = ttk.Frame(left_panel)
        btn_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Add", command=self.add_student, width=8).grid(row=0, column=0, padx=5)
        ttk.Button(btn_frame, text="Update", command=self.update_student, width=8).grid(row=0, column=1, padx=5)
        ttk.Button(btn_frame, text="Delete", command=self.delete_student, width=8).grid(row=0, column=2, padx=5)
        ttk.Button(btn_frame, text="Clear Form", command=self.clear_form).grid(row=1, column=0, columnspan=3, pady=10, sticky="ew")
        
        # Smart Report Card Panel
        report_frame = ttk.LabelFrame(left_panel, text="📊 Academic Report Card", padding=10)
        report_frame.grid(row=6, column=0, columnspan=2, sticky="nsew", pady=10)
        self.result_lbl = ttk.Label(
            report_frame, 
            text="Select a student from the table\nright to view their full results.", 
            justify=tk.LEFT,
            font=("Consolas", 10)
        )
        self.result_lbl.pack(anchor=tk.W)
        
        # -----------------------------------------
        # RIGHT PANEL: Data Table
        # -----------------------------------------
        right_panel = ttk.Frame(content_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Scrollbars for Treeview
        tree_scroll_y = ttk.Scrollbar(right_panel)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Treeview Configuration
        columns = ("ID", "Name", "Math", "Science", "English", "Average", "Status")
        self.tree = ttk.Treeview(right_panel, columns=columns, show="headings", yscrollcommand=tree_scroll_y.set)
        
        # Define Columns
        col_widths = {"ID": 40, "Name": 160, "Math": 65, "Science": 65, "English": 65, "Average": 80, "Status": 70}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=col_widths[col], anchor=tk.CENTER if col != "Name" else tk.W)
            
        tree_scroll_y.config(command=self.tree.yview)
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Bind row selection event
        self.tree.bind("<<TreeviewSelect>>", self.on_tree_select)
        
    # --- LOGIC METHODS ---
    
    def refresh_table(self):
        """Fetches latest data from SQLite and populates Treeview."""
        # Clear existing rows
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        # Refetch using Database object
        students = self.db.get_all_students()
        for s in students:
            # We are using our OOP Student model functions to dynamically generate Result & Average!
            self.tree.insert("", tk.END, values=(
                s.student_id, 
                s.name, 
                s.math_mark, 
                s.science_mark, 
                s.english_mark,
                f"{s.get_average():.1f}%",
                s.get_result_status()
            ))
            
    def get_form_data(self):
        """Helper to collect and validate form input."""
        name = self.name_var.get().strip()
        try:
            math = float(self.math_var.get())
            sci = float(self.sci_var.get())
            eng = float(self.eng_var.get())
            return name, math, sci, eng
        except ValueError:
            messagebox.showerror("Validation Error", "Please ensure all Marks are valid numbers.")
            return None
            
    def add_student(self):
        data = self.get_form_data()
        if not data: return
        name, math, sci, eng = data
        
        if not name:
            messagebox.showerror("Validation Error", "Student Name is required.")
            return
            
        # Using Student object
        new_s = Student(None, name, math, sci, eng)
        self.db.add_student(new_s)
        
        self.refresh_table()
        self.clear_form()
        messagebox.showinfo("Success", f"{name} successfully added to database.")
        
    def update_student(self):
        s_id = self.id_var.get()
        if not s_id:
            messagebox.showerror("Selection Error", "Please click on a student in the table to update.")
            return
            
        data = self.get_form_data()
        if not data: return
        name, math, sci, eng = data
        
        self.db.update_student(int(s_id), name, math, sci, eng)
        self.refresh_table()
        self.clear_form()
        messagebox.showinfo("Success", "Student record updated.")
        
    def delete_student(self):
        s_id = self.id_var.get()
        if not s_id:
            messagebox.showerror("Selection Error", "Please click on a student in the table to delete.")
            return
            
        name = self.name_var.get()
        if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to completely delete {name}'s record?"):
            self.db.delete_student(int(s_id))
            self.refresh_table()
            self.clear_form()
            
    def clear_form(self):
        self.id_var.set("")
        self.name_var.set("")
        self.math_var.set("")
        self.sci_var.set("")
        self.eng_var.set("")
        self.result_lbl.config(text="Select a student from the table\nright to view their full results.")
        # Clear Treeview selection
        for item in self.tree.selection():
            self.tree.selection_remove(item)
            
    def on_tree_select(self, event):
        """Fires when a row in the Treeview is clicked. Populates UI."""
        selected = self.tree.selection()
        if selected:
            item = self.tree.item(selected[0])['values']
            if item:
                # Set form fields
                self.id_var.set(item[0])
                self.name_var.set(item[1])
                self.math_var.set(item[2])
                self.sci_var.set(item[3])
                self.eng_var.set(item[4])
                
                # Re-calculate cleanly to display in "Report Card"
                total = float(item[2]) + float(item[3]) + float(item[4])
                avg = item[5]
                status = item[6]
                
                res_text = (
                    f"Name     : {item[1]}\n"
                    f"Total    : {total} / 300\n"
                    f"Average  : {avg}\n"
                    f"Status   : {status}"
                )
                self.result_lbl.config(text=res_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
