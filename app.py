import streamlit as st

st.set_page_config(page_title="Student Binary Search", page_icon="🔍")

students = [
    [101, "Amit"],
    [102, "Priya"],
    [103, "Rahul"],
    [104, "Sneha"],
    [105, "Rohan"],
]

st.title("🔍 Student Record Search")
st.caption("Binary search on a sorted list of roll numbers")

st.dataframe(
    {"Roll Number": [s[0] for s in students], "Name": [s[1] for s in students]},
    hide_index=True,
)

roll = int(st.number_input("Enter roll number to search", min_value=0, value=101, step=1))

if st.button("Search", type="primary"):
    low = 0
    high = len(students) - 1
    found = False
    steps = []

    while low <= high:
        mid = (low + high) // 2
        steps.append(f"low={low}, high={high}, mid={mid} → roll {students[mid][0]}")
        if students[mid][0] == roll:
            st.success("Student Found!")
            st.write(f"**Roll Number:** {students[mid][0]}")
            st.write(f"**Name:** {students[mid][1]}")
            found = True
            break
        elif students[mid][0] < roll:
            low = mid + 1
        else:
            high = mid - 1

    if not found:
        st.error("Student Record Not Found!")

    with st.expander("Show search steps"):
        for s in steps:
            st.write(s)
