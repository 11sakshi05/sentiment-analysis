```python
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

# =========================================================
# DATABASE CONNECTION
# =========================================================

conn = sqlite3.connect("college_event.db")
cursor = conn.cursor()

# Student Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Student (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT,
    phone TEXT,
    department TEXT
)
""")

# Events Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Events (
    event_id INTEGER PRIMARY KEY AUTOINCREMENT,
    event_name TEXT NOT NULL,
    event_date TEXT,
    venue TEXT,
    organizer TEXT
)
""")

# Registration Table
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
root.minsize(1000, 600)
root.configure(bg="#F5F7FA")


# =========================================================
# COLORS
# =========================================================

DARK_BLUE = "#1F4E78"
BLUE = "#2F75B5"
LIGHT_BLUE = "#D9EAF7"

WHITE = "#FFFFFF"
LIGHT_BG = "#F5F7FA"
LIGHT_GRAY = "#E7EAF0"

BLACK = "#222222"
GRAY = "#666666"

GREEN = "#548235"
RED = "#C00000"


# =========================================================
# TKINTER STYLE
# =========================================================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=BLACK,
    rowheight=34,
    fieldbackground=WHITE,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=DARK_BLUE,
    foreground=WHITE,
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", LIGHT_BLUE)],
    foreground=[("selected", BLACK)]
)


# =========================================================
# COMMON FUNCTIONS
# =========================================================

def clear_content():

    for widget in content_frame.winfo_children():
        widget.destroy()


# =========================================================
# DASHBOARD
# =========================================================

def dashboard():

    clear_content()

    # Page Title
    tk.Label(
        content_frame,
        text="⌂  Dashboard",
        font=("Arial", 24, "bold"),
        bg=LIGHT_BG,
        fg=DARK_BLUE
    ).pack(anchor="w", pady=(5, 20))

    # Get database counts
    cursor.execute("SELECT COUNT(*) FROM Student")
    student_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Events")
    event_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM Registration")
    registration_count = cursor.fetchone()[0]

    # Cards
    cards = tk.Frame(
        content_frame,
        bg=LIGHT_BG
    )

    cards.pack(fill="x")

    create_card(
        cards,
        "Students",
        student_count,
        "👤",
        DARK_BLUE,
        0
    )

    create_card(
        cards,
        "Events",
        event_count,
        "★",
        BLUE,
        1
    )

    create_card(
        cards,
        "Registrations",
        registration_count,
        "✓",
        GREEN,
        2
    )

    # Welcome Box
    welcome = tk.Frame(
        content_frame,
        bg=WHITE,
        highlightbackground=LIGHT_GRAY,
        highlightthickness=1
    )

    welcome.pack(
        fill="both",
        expand=True,
        pady=30
    )

    tk.Label(
        welcome,
        text="College Event Management System",
        font=("Arial", 25, "bold"),
        bg=WHITE,
        fg=DARK_BLUE
    ).pack(pady=(80, 10))

    tk.Label(
        welcome,
        text="Manage Students • Events • Registrations",
        font=("Arial", 13),
        bg=WHITE,
        fg=GRAY
    ).pack()

    tk.Label(
        welcome,
        text="Python + Tkinter + SQLite",
        font=("Arial", 11),
        bg=WHITE,
        fg=GRAY
    ).pack(pady=15)


def create_card(parent, title, value, symbol, color, column):

    parent.columnconfigure(column, weight=1)

    card = tk.Frame(
        parent,
        bg=WHITE,
        height=125,
        highlightbackground=LIGHT_GRAY,
        highlightthickness=1
    )

    card.grid(
        row=0,
        column=column,
        padx=8,
        sticky="nsew"
    )

    card.grid_propagate(False)

    # Symbol
    tk.Label(
        card,
        text=symbol,
        font=("Arial", 22, "bold"),
        bg=WHITE,
        fg=color
    ).pack(
        side="left",
        padx=(20, 10)
    )

    info = tk.Frame(
        card,
        bg=WHITE
    )

    info.pack(
        side="left",
        pady=22
    )

    tk.Label(
        info,
        text=title,
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=GRAY
    ).pack(anchor="w")

    tk.Label(
        info,
        text=str(value),
        font=("Arial", 25, "bold"),
        bg=WHITE,
        fg=color
    ).pack(anchor="w")


# =========================================================
# STUDENT MANAGEMENT
# =========================================================

def student_page():

    clear_content()

    tk.Label(
        content_frame,
        text="👤  Student Management",
        font=("Arial", 24, "bold"),
        bg=LIGHT_BG,
        fg=DARK_BLUE
    ).pack(anchor="w", pady=(5, 20))

    # Form
    form = tk.Frame(
        content_frame,
        bg=WHITE,
        highlightbackground=LIGHT_GRAY,
        highlightthickness=1
    )

    form.pack(
        fill="x",
        pady=(0, 15)
    )

    # Name
    tk.Label(
        form,
        text="Student Name",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=BLACK
    ).grid(row=0, column=0, padx=15, pady=15, sticky="w")

    name_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=25,
        relief="solid",
        bd=1
    )

    name_entry.grid(
        row=0,
        column=1,
        padx=5,
        pady=15
    )

    # Email
    tk.Label(
        form,
        text="Email",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=BLACK
    ).grid(row=0, column=2, padx=15)

    email_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=25,
        relief="solid",
        bd=1
    )

    email_entry.grid(
        row=0,
        column=3,
        padx=5
    )

    # Phone
    tk.Label(
        form,
        text="Phone",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=BLACK
    ).grid(row=1, column=0, padx=15, pady=15)

    phone_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=25,
        relief="solid",
        bd=1
    )

    phone_entry.grid(
        row=1,
        column=1,
        padx=5
    )

    # Department
    tk.Label(
        form,
        text="Department",
        font=("Arial", 10, "bold"),
        bg=WHITE,
        fg=BLACK
    ).grid(row=1, column=2, padx=15)

    dept_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=25,
        relief="solid",
        bd=1
    )

    dept_entry.grid(
        row=1,
        column=3,
        padx=5
    )

    # Table
    table_frame = tk.Frame(
        content_frame,
        bg=WHITE
    )

    table_frame.pack(
        fill="both",
        expand=True
    )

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

    for column in columns:

        tree.heading(
            column,
            text=column
        )

        tree.column(
            column,
            width=150
        )

    tree.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    def load_students():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute(
            "SELECT * FROM Student"
        )

        for row in cursor.fetchall():
            tree.insert(
                "",
                tk.END,
                values=row
            )

    def add_student():

        name = name_entry.get()
        email = email_entry.get()
        phone = phone_entry.get()
        department = dept_entry.get()

        if name == "":

            messagebox.showwarning(
                "Warning",
                "Please enter student name."
            )

            return

        cursor.execute("""
        INSERT INTO Student
        (name, email, phone, department)
        VALUES (?, ?, ?, ?)
        """, (
            name,
            email,
            phone,
            department
        ))

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student added successfully."
        )

        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        dept_entry.delete(0, tk.END)

        load_students()

    tk.Button(
        form,
        text="＋  Add Student",
        command=add_student,
        bg=DARK_BLUE,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=20,
        pady=8,
        cursor="hand2"
    ).grid(
        row=2,
        column=1,
        pady=15
    )

    load_students()


# =========================================================
# EVENT MANAGEMENT
# =========================================================

def event_page():

    clear_content()

    tk.Label(
        content_frame,
        text="★  Event Management",
        font=("Arial", 24, "bold"),
        bg=LIGHT_BG,
        fg=DARK_BLUE
    ).pack(anchor="w", pady=(5, 20))

    form = tk.Frame(
        content_frame,
        bg=WHITE,
        highlightbackground=LIGHT_GRAY,
        highlightthickness=1
    )

    form.pack(
        fill="x",
        pady=(0, 15)
    )

    # Event Name
    tk.Label(
        form,
        text="Event Name",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=0, padx=10, pady=15)

    name_entry = tk.Entry(
        form,
        font=("Arial", 10),
        width=18
    )

    name_entry.grid(row=0, column=1)

    # Date
    tk.Label(
        form,
        text="Event Date",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=2, padx=10)

    date_entry = tk.Entry(
        form,
        font=("Arial", 10),
        width=18
    )

    date_entry.grid(row=0, column=3)

    # Venue
    tk.Label(
        form,
        text="Venue",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=4, padx=10)

    venue_entry = tk.Entry(
        form,
        font=("Arial", 10),
        width=18
    )

    venue_entry.grid(row=0, column=5)

    # Organizer
    tk.Label(
        form,
        text="Organizer",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=6, padx=10)

    organizer_entry = tk.Entry(
        form,
        font=("Arial", 10),
        width=18
    )

    organizer_entry.grid(row=0, column=7)

    # Table
    table_frame = tk.Frame(
        content_frame,
        bg=WHITE
    )

    table_frame.pack(
        fill="both",
        expand=True
    )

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

    for column in columns:

        tree.heading(
            column,
            text=column
        )

        tree.column(
            column,
            width=170
        )

    tree.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    def load_events():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute(
            "SELECT * FROM Events"
        )

        for row in cursor.fetchall():

            tree.insert(
                "",
                tk.END,
                values=row
            )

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
            "Event added successfully."
        )

        name_entry.delete(0, tk.END)
        date_entry.delete(0, tk.END)
        venue_entry.delete(0, tk.END)
        organizer_entry.delete(0, tk.END)

        load_events()

    tk.Button(
        form,
        text="＋  Add Event",
        command=add_event,
        bg=DARK_BLUE,
        fg=WHITE,
        activebackground=BLUE,
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=18,
        pady=8,
        cursor="hand2"
    ).grid(
        row=1,
        column=3,
        pady=15
    )

    load_events()


# =========================================================
# REGISTRATION MANAGEMENT
# =========================================================

def registration_page():

    clear_content()

    tk.Label(
        content_frame,
        text="✓  Event Registration",
        font=("Arial", 24, "bold"),
        bg=LIGHT_BG,
        fg=DARK_BLUE
    ).pack(anchor="w", pady=(5, 20))

    form = tk.Frame(
        content_frame,
        bg=WHITE,
        highlightbackground=LIGHT_GRAY,
        highlightthickness=1
    )

    form.pack(
        fill="x",
        pady=(0, 15)
    )

    tk.Label(
        form,
        text="Student ID",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=0, padx=20, pady=20)

    student_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=20
    )

    student_entry.grid(row=0, column=1)

    tk.Label(
        form,
        text="Event ID",
        font=("Arial", 10, "bold"),
        bg=WHITE
    ).grid(row=0, column=2, padx=20)

    event_entry = tk.Entry(
        form,
        font=("Arial", 11),
        width=20
    )

    event_entry.grid(row=0, column=3)

    # Table
    table_frame = tk.Frame(
        content_frame,
        bg=WHITE
    )

    table_frame.pack(
        fill="both",
        expand=True
    )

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

    for column in columns:

        tree.heading(
            column,
            text=column
        )

        tree.column(
            column,
            width=170
        )

    tree.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=10
    )

    def load_registrations():

        for item in tree.get_children():
            tree.delete(item)

        cursor.execute(
            "SELECT * FROM Registration"
        )

        for row in cursor.fetchall():

            tree.insert(
                "",
                tk.END,
                values=row
            )

    def register_student():

        student_id = student_entry.get()
        event_id = event_entry.get()

        if student_id == "" or event_id == "":

            messagebox.showwarning(
                "Warning",
                "Please enter Student ID and Event ID."
            )

            return

        # Check Student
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

        # Check Event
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
            "Student registered successfully."
        )

        student_entry.delete(0, tk.END)
        event_entry.delete(0, tk.END)

        load_registrations()

    tk.Button(
        form,
        text="✓  Register",
        command=register_student,
        bg=GREEN,
        fg=WHITE,
        activebackground="#3F6328",
        activeforeground=WHITE,
        font=("Arial", 10, "bold"),
        relief="flat",
        padx=20,
        pady=8,
        cursor="hand2"
    ).grid(
        row=1,
        column=2,
        pady=15
    )

    load_registrations()


# =========================================================
# SIDEBAR
# =========================================================

sidebar = tk.Frame(
    root,
    bg=LIGHT_BLUE,
    width=230
)

sidebar.pack(
    side="left",
    fill="y"
)

sidebar.pack_propagate(False)


# Application Name
tk.Label(
    sidebar,
    text="CEMS",
    font=("Arial", 28, "bold"),
    bg=LIGHT_BLUE,
    fg=DARK_BLUE
).pack(pady=(30, 2))

tk.Label(
    sidebar,
    text="College Event Management",
    font=("Arial", 9),
    bg=LIGHT_BLUE,
    fg=GRAY
).pack(pady=(0, 30))


# Sidebar Button Function
def sidebar_button(text, command):

    button = tk.Button(
        sidebar,
        text=text,
        command=command,
        anchor="w",
        bg=LIGHT_BLUE,
        fg=BLACK,
        activebackground=DARK_BLUE,
        activeforeground=WHITE,
        font=("Arial", 11, "bold"),
        relief="flat",
        bd=0,
        padx=25,
        pady=13,
        cursor="hand2"
    )

    button.pack(
        fill="x",
        padx=8,
        pady=3
    )


# Sidebar Menu
sidebar_button("⌂   Dashboard", dashboard)
sidebar_button("👤   Students", student_page)
sidebar_button("★   Events", event_page)
sidebar_button("✓   Registration", registration_page)


# Exit Button
def exit_application():

    result = messagebox.askyesno(
        "Exit",
        "Do you want to exit the application?"
    )

    if result:

        conn.close()
        root.destroy()


tk.Button(
    sidebar,
    text="Exit",
    command=exit_application,
    anchor="w",
    bg=LIGHT_BLUE,
    fg=RED,
    activebackground=RED,
    activeforeground=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=25,
    pady=13,
    cursor="hand2"
).pack(
    side="bottom",
    fill="x",
    padx=8,
    pady=20
)


# =========================================================
# MAIN CONTENT AREA
# =========================================================

main_area = tk.Frame(
    root,
    bg=LIGHT_BG
)

main_area.pack(
    side="right",
    fill="both",
    expand=True
)


# =========================================================
# TOP BAR
# =========================================================

topbar = tk.Frame(
    main_area,
    bg=WHITE,
    height=65,
    highlightbackground=LIGHT_GRAY,
    highlightthickness=1
)

topbar.pack(
    fill="x"
)

topbar.pack_propagate(False)


tk.Label(
    topbar,
    text="College Event Management System",
    font=("Arial", 17, "bold"),
    bg=WHITE,
    fg=DARK_BLUE
).pack(
    side="left",
    padx=25,
    pady=18
)

tk.Label(
    topbar,
    text="Admin Panel",
    font=("Arial", 10),
    bg=WHITE,
    fg=GRAY
).pack(
    side="right",
    padx=25
)


# =========================================================
# CONTENT FRAME
# =========================================================

content_frame = tk.Frame(
    main_area,
    bg=LIGHT_BG
)

content_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


# =========================================================
# START APPLICATION
# =========================================================

dashboard()

root.mainloop()
```
