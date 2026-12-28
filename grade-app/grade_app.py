# Without session state, the list of students will reset every time the page is refreshed.

# import streamlit as st

# students = []

# st.title("Grade Manager")

# with st.form("add_student"):
#     name = st.text_input("Name", max_chars=20)
#     mark = st.number_input("Mark", min_value=0.0, max_value=100.0, step=1.0)
#     submitted = st.form_submit_button("Add student")

# if submitted:
#     students.append({"name": name.strip(), "mark": mark})

# st.write(students)

#with session state, the list of students will persist across page refreshes.

import streamlit as st

MAX_NAME_LENGTH = 20


def get_grade(mark):
    """Same scale as Day 2. Boundaries are inclusive."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def check_name(name):
    """Return an error message, or None if the name is fine."""
    if not name:
        return "Name cannot be blank."
    if any(ch.isdigit() for ch in name):
        return "Name cannot contain numbers."
    if not name[0].isalpha() or not all(ch.isalpha() or ch in " .'-" for ch in name):
        return "Name cannot contain special characters."
    return None


def names_with_mark(students, target):
    return ", ".join(
        f"{s['name']} (No. {number})"
        for number, s in enumerate(students, start=1)
        if s["mark"] == target
    )


st.title("Grade Manager")

# A plain list would be recreated on every rerun; session_state is kept
if "students" not in st.session_state:
    st.session_state.students = []
students = st.session_state.students

# ---- Form ----
with st.form("add_student", clear_on_submit=True):
    name = st.text_input("Name", max_chars=MAX_NAME_LENGTH)
    mark = st.number_input("Mark (0-100)", min_value=0.0, max_value=100.0,
                           value=None, step=1.0)
    submitted = st.form_submit_button("Add student")

if submitted:
    name = " ".join(name.split())
    error = check_name(name)
    if error:
        st.error(error)
    elif mark is None:
        st.error("Enter a mark from 0 to 100.")
    else:
        if any(s["name"].lower() == name.lower() for s in students):
            st.info(f"There is more than one {name}. Use the No. column to tell them apart.")
        students.append({"name": name, "mark": mark})
        st.success(f"Added {name}.")

# ---- Results (after the form, so a new student shows immediately) ----
if not students:
    st.write("No students yet.")
else:
    marks = [s["mark"] for s in students]
    highest, lowest = max(marks), min(marks)

    col1, col2, col3 = st.columns(3)
    col1.metric("Class average", f"{sum(marks) / len(marks):.2f}")
    col2.metric("Highest", f"{highest:g}")
    col2.caption(names_with_mark(students, highest))
    col3.metric("Lowest", f"{lowest:g}")
    col3.caption(names_with_mark(students, lowest))

    st.dataframe(
        [
            {"No.": number, "Name": s["name"], "Mark": s["mark"], "Grade": get_grade(s["mark"])}
            for number, s in enumerate(students, start=1)
        ],
        hide_index=True,
    )