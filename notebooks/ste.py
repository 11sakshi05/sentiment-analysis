import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

# =========================================================
# DATABASE
# =========================================================

conn = sqlite3.connect("college_event.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Student (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    department TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_name TEXT NOT NULL,
    event_date TEXT,
    venue TEXT,
    organizer TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Registration (
    registration_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    event_id INTEGER,
    registration_date TEXT,
    status TEXT,
    FOREIGN KEY(student_id) REFERENCES Student(student_id),
    FOREIGN KEY(event_id) REFERENCES Events(event_id)
)
""")

conn.commit()


# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()
root.title("College Event Management System")
root.geometry("1200x700")
root.configure(bg="#f4f6f9")
root.resizable(True, True)


# =========================================================
# COLORS
# =========================================================

SIDEBAR = "#172554"
PRIMARY = "#2563eb"
SECONDARY = "#3b82f6"
WHITE = "#ffffff"
BG = "#f4f6f9"
TEXT = "#1e293b"
LIGHT = "#e2e8f0"
SUCCESS = "#16a34a"
DANGER = "#dc2626"


# =========================================================
# STYLE
# =========================================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground=TEXT,
    rowheight=35,
    fieldbackground="white",
    font=("Segoe UI", 10)
)

style.configure(
    "Treeview.Heading",
    background=PRIMARY,
    foreground="white",
    font=("Segoe UI", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", "#bfdbfe")],
    foreground=[("selected", TEXT)]
)


# =========================================================
# FUNCTIONS
# =========================================================

def clear_content():
    for widget in content_frame.winfo_children():
        widget.destroy()


def dashboard():

    clear_content()

    title = tk.Label(
        content_frame,
        text="Dashboard",
        font=("Segoe UI", 26, "bold"),
        bg=BG,
        fg=TEXT
    )
    title.pack(anchor="w", pady=(10, 20))

    # Get counts
    cursor.execute("SELECT COUNT(*) FROM Student")
    students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Events")
    events = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Registration")
    registrations = cursor.fetchone()[0]

    # Cards
    cards_frame = tk.Frame(content_frame, bg=BG)
    cards_frame.pack(fill="x")

    create_card(
        cards_frame,
        "TOTAL STUDENTS",
        str(students),
        "#2563eb",
        0
    )

    create_card(
        cards_frame,
        "TOTAL EVENTS",
        str(events),
        "#7c3aed",
        1
    )

    create_card(
        cards_frame,
        "REGISTRATIONS",
        str(registrations),
        "#16a34a",
        2
    )

    # Welcome box
    welcome = tk.Frame(
        content_frame,
        bg=WHITE,
        highlightbackground=LIGHT,
        highlightthickness=1
    )
    welcome.pack(fill="both", expand=True, pady=30)

    tk.Label(
        welcome,
        text="College Event Management System",
        font=("Segoe UI", 24, "bold"),
        bg=WHITE,
        fg=PRIMARY
    ).pack(pady=(80, 10))

    tk.Label(
        welcome,
        text="Manage students, events and registrations easily",
        font=("Segoe UI", 13),
        bg=WHITE,
        fg="#64748b"
    ).pack()

    tk.Label(
        welcome,
        text="Python + Tkinter + SQLite",
        font=("Segoe UI", 11, "italic"),
        bg=WHITE,
        fg="#94a3b8"
    ).pack(pady=15)


def create_card(parent, title, value, color, column):

    card = tk.Frame(
        parent,
        bg=WHITE,
        width=250,
        height=130,
        highlightbackground=LIGHT,
        highlightthickness=1
    )

    card.grid(row=0, column=column, padx=10, sticky="ew")
    card.grid_propagate(False)

    parent.columnconfigure(column, weight=1)

    tk.Label(
        card,
        text=title,
        font=("Segoe UI", 10, "bold"),
        bg=WHITE,
        fg="#64748b"
    ).pack(anchor="w", padx=20, pady=(20, 5))

    tk.Label(
        card,
        text=value,
        font=("Segoe UI", 28, "bold"),
        bg=WHITE,
        fg=color
    ).pack(anchor="w", padx=20)


# =========================================================
# STUDENT MANAGEMENT
# =========================================================

def student_page():

    clear_content()

    tk.Label(
        content_frame,
        text="Student Management",
        font=("Segoe UI", 24, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", pady=10)

    form = tk.Frame(content_frame, bg=WHITE)
    form.pack(fill="x", pady=10)

    tk.Label(form, text="Student Name",
             bg=WHITE, fg=TEXT,
             font=("Segoe UI", 10, "bold")).grid(
                 row=0, column=0, padx=15, pady=15)

    name_entry = tk.Entry(form, font=("Segoe UI", 11), width=25)
    name_entry.grid(row=0, column=1, padx=10)

    tk.Label(form, text="Email",
             bg=WHITE, fg=TEXT,
             font=("Segoe UI", 10, "bold")).grid(
                 row=0, column=2, padx=15)

    email_entry = tk.Entry(form, font=("Segoe UI", 11), width=25)
    email_entry.grid(row=0, column=3, padx=10)

    tk.Label(form, text="Phone",
             bg=WHITE, fg=TEXT,
             font=("Segoe UI", 10, "bold")).grid(
                 row=1, column=0, padx=15, pady=15)

    phone_entry = tk.Entry(form, font=("Segoe UI", 11), width=25)
    phone_entry.grid(row=1, column=1, padx=10)

    tk.Label(form, text="Department",
             bg=WHITE, fg=TEXT,
             font=("Segoe UI", 10, "bold")).grid(
                 row=1, column=2, padx=15)

    dept_entry = tk.Entry(form, font=("Segoe UI", 11), width=25)
    dept_entry.grid(row=1, column=3, padx=10)

    def add_student():

        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        dept = dept_entry.get()

        if name == "":
            messagebox.showwarning(
                "Warning",
                "Please enter student name."
            )
            return

        cursor.execute("""
        INSERT INTO Student(name, email, phone, department)
        VALUES (?, ?, ?, ?)
        """, (name, email, phone, dept))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student added successfully!"
        )

        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        dept_entry.delete(0, tk.END)

        load_students()

    tk.Button(
        form,
        text="＋ Add Student",
        command=add_student,
        bg=PRIMARY,
        fg=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=15,
        pady=8,
        cursor="hand2"
    ).grid(row=2, column=1, pady=15)

    # Table
    table_frame = tk.Frame(content_frame, bg=WHITE)
    table_frame.pack(fill="both", expand=True, pady=10)

    columns = (
        "ID",
        "Name",
        "Email",
        "Phone",
        "Department"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150)

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_students():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute("SELECT * FROM Student")

        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    load_students()


# =========================================================
# EVENT MANAGEMENT
# =========================================================

def event_page():

    clear_content()

    tk.Label(
        content_frame,
        text="Event Management",
        font=("Segoe UI", 24, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", pady=10)

    form = tk.Frame(content_frame, bg=WHITE)
    form.pack(fill="x", pady=10)

    labels = [
        "Event Name",
        "Event Date",
        "Venue",
        "Organizer"
    ]

    entries = []

    for i, label in enumerate(labels):

        tk.Label(
            form,
            text=label,
            bg=WHITE,
            fg=TEXT,
            font=("Segoe UI", 10, "bold")
        ).grid(
            row=0,
            column=i * 2,
            padx=10,
            pady=15
        )

        entry = tk.Entry(
            form,
            width=18,
            font=("Segoe UI", 10)
        )

        entry.grid(
            row=0,
            column=i * 2 + 1,
            padx=5
        )

        entries.append(entry)

    name_entry, date_entry, venue_entry, organizer_entry = entries

    def add_event():

        if name_entry.get() == "":
            messagebox.showwarning(
                "Warning",
                "Please enter event name."
            )
            return

        cursor.execute("""
        INSERT INTO Events
        (event_name, event_date, venue, organizer)
        VALUES (?, ?, ?, ?)
        """, (
            name_entry.get(),
            date_entry.get(),
            venue_entry.get(),
            organizer_entry.get()
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Event added successfully!"
        )

        for entry in entries:
            entry.delete(0, tk.END)

        load_events()

    tk.Button(
        form,
        text="＋ Add Event",
        command=add_event,
        bg=PRIMARY,
        fg=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=15,
        pady=8,
        cursor="hand2"
    ).grid(row=1, column=3, pady=15)

    # Table
    table_frame = tk.Frame(content_frame, bg=WHITE)
    table_frame.pack(fill="both", expand=True, pady=10)

    columns = (
        "ID",
        "Event Name",
        "Date",
        "Venue",
        "Organizer"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=180)

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_events():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute("SELECT * FROM Events")

        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    load_events()


# =========================================================
# REGISTRATION
# =========================================================

def registration_page():

    clear_content()

    tk.Label(
        content_frame,
        text="Event Registration",
        font=("Segoe UI", 24, "bold"),
        bg=BG,
        fg=TEXT
    ).pack(anchor="w", pady=10)

    form = tk.Frame(content_frame, bg=WHITE)
    form.pack(fill="x", pady=10)

    tk.Label(
        form,
        text="Student ID",
        bg=WHITE,
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=0, padx=15, pady=20)

    student_entry = tk.Entry(
        form,
        font=("Segoe UI", 11),
        width=20
    )
    student_entry.grid(row=0, column=1)

    tk.Label(
        form,
        text="Event ID",
        bg=WHITE,
        font=("Segoe UI", 10, "bold")
    ).grid(row=0, column=2, padx=15)

    event_entry = tk.Entry(
        form,
        font=("Segoe UI", 11),
        width=20
    )
    event_entry.grid(row=0, column=3)

    def register():

        student_id = student_entry.get()
        event_id = event_entry.get()

        if student_id == "" or event_id == "":
            messagebox.showwarning(
                "Warning",
                "Please enter Student ID and Event ID."
            )
            return

        # Check student
        cursor.execute(
            "SELECT * FROM Student WHERE student_id=?",
            (student_id,)
        )

        if cursor.fetchone() is None:
            messagebox.showerror(
                "Error",
                "Student ID does not exist."
            )
            return

        # Check event
        cursor.execute(
            "SELECT * FROM Events WHERE event_id=?",
            (event_id,)
        )

        if cursor.fetchone() is None:
            messagebox.showerror(
                "Error",
                "Event ID does not exist."
            )
            return

        cursor.execute("""
        INSERT INTO Registration
        (student_id, event_id, registration_date, status)
        VALUES (?, ?, ?, ?)
        """, (
            student_id,
            event_id,
            str(date.today()),
            "Registered"
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student registered successfully!"
        )

        student_entry.delete(0, tk.END)
        event_entry.delete(0, tk.END)

        load_registrations()

    tk.Button(
        form,
        text="✓ Register",
        command=register,
        bg=SUCCESS,
        fg=WHITE,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=20,
        pady=8,
        cursor="hand2"
    ).grid(row=1, column=2, pady=15)

    # Registration table
    table_frame = tk.Frame(content_frame, bg=WHITE)
    table_frame.pack(fill="both", expand=True, pady=10)

    columns = (
        "Registration ID",
        "Student ID",
        "Event ID",
        "Registration Date",
        "Status"
    )

    tree = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings"
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=170)

    tree.pack(fill="both", expand=True, padx=10, pady=10)

    def load_registrations():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute("SELECT * FROM Registration")

        for row in cursor.fetchall():
            tree.insert("", tk.END, values=row)

    load_registrations()


# =========================================================
# SIDEBAR
# =========================================================

sidebar = tk.Frame(
    root,
    bg=SIDEBAR,
    width=240
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


# Logo / Title
tk.Label(
    sidebar,
    text="CEMS",
    font=("Segoe UI", 28, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack(pady=(35, 0))

tk.Label(
    sidebar,
    text="College Event Management",
    font=("Segoe UI", 9),
    bg=SIDEBAR,
    fg="#cbd5e1"
).pack(pady=(0, 30))


def sidebar_button(text, command):

    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        anchor="w",
        bg=SIDEBAR,
        fg="#e2e8f0",
        activebackground="#1e40af",
        activeforeground=WHITE,
        font=("Segoe UI", 11),
        relief="flat",
        bd=0,
        padx=25,
        pady=14,
        cursor="hand2"
    )

    button.pack(fill="x", pady=2)

    return button


sidebar_button("⌂   Dashboard", dashboard)
sidebar_button("👨‍🎓   Students", student_page)
sidebar_button("📅   Events", event_page)
sidebar_button("✓   Registration", registration_page)


# Exit button
def exit_app():

    if messagebox.askyesno(
        "Exit",
        "Do you want to exit the application?"
    ):
        conn.close()
        root.destroy()


tk.Button(
    sidebar,
    text="⏻   Exit",
    command=exit_app,
    anchor="w",
    bg=SIDEBAR,
    fg="#fca5a5",
    activebackground="#991b1b",
    activeforeground=WHITE,
    font=("Segoe UI", 11),
    relief="flat",
    padx=25,
    pady=14,
    cursor="hand2"
).pack(
    side="bottom",
    fill="x",
    pady=20
)


# =========================================================
# CONTENT AREA
# =========================================================

main_area = tk.Frame(
    root,
    bg=BG
)

main_area.pack(
    side="right",
    fill="both",
    expand=True
)


# Top bar
topbar = tk.Frame(
    main_area,
    bg=WHITE,
    height=65
)

topbar.pack(
    fill="x"
)

topbar.pack_propagate(False)

tk.Label(
    topbar,
    text="College Event Management System",
    font=("Segoe UI", 17, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(
    side="left",
    padx=25,
    pady=18
)

tk.Label(
    topbar,
    text="Admin Panel",
    font=("Segoe UI", 10),
    bg=WHITE,
    fg="#64748b"
).pack(
    side="right",
    padx=25
)


# Main content
content_frame = tk.Frame(
    main_area,
    bg=BG
)

content_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


# Start Dashboard
dashboard()


# =========================================================
# RUN APPLICATION
# =========================================================

root.mainloop()