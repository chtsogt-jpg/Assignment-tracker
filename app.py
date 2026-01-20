import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
import os

# Page config
st.set_page_config(
    page_title="Assignment Tracker",
    page_icon="📚",
    layout="wide"
)

# Data file path
DATA_FILE = "assignments.json"

def load_assignments():
    """Load assignments from JSON file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_assignments(assignments):
    """Save assignments to JSON file"""
    with open(DATA_FILE, "w") as f:
        json.dump(assignments, f, indent=2)

def get_status_color(due_date_str):
    """Get status color based on due date"""
    due_date = datetime.strptime(due_date_str, "%Y-%m-%d").date()
    today = datetime.now().date()
    days_until = (due_date - today).days

    if days_until < 0:
        return "🔴", "Overdue", "#ff4b4b"
    elif days_until == 0:
        return "🟠", "Due Today", "#ffa500"
    elif days_until <= 3:
        return "🟡", "Due Soon", "#ffd700"
    else:
        return "🟢", "On Track", "#00cc00"

def get_priority_value(priority):
    """Convert priority to numeric value for sorting"""
    priority_map = {"High": 3, "Medium": 2, "Low": 1}
    return priority_map.get(priority, 0)

# Initialize session state
if "assignments" not in st.session_state:
    st.session_state.assignments = load_assignments()

# Title
st.title("📚 Assignment Tracker")
st.markdown("Track your assignments with due dates, reminders, and priority sorting")

# Sidebar - Add new assignment
st.sidebar.header("➕ Add New Assignment")

with st.sidebar.form("add_assignment", clear_on_submit=True):
    name = st.text_input("Assignment Name")
    subject = st.text_input("Subject/Course")
    due_date = st.date_input("Due Date", min_value=datetime.now().date())
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])
    notes = st.text_area("Notes (optional)")

    submitted = st.form_submit_button("Add Assignment", use_container_width=True)

    if submitted and name:
        new_assignment = {
            "id": len(st.session_state.assignments) + 1,
            "name": name,
            "subject": subject,
            "due_date": due_date.strftime("%Y-%m-%d"),
            "priority": priority,
            "notes": notes,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        st.session_state.assignments.append(new_assignment)
        save_assignments(st.session_state.assignments)
        st.sidebar.success(f"Added: {name}")
        st.rerun()

# Main content
col1, col2, col3 = st.columns(3)

# Stats
active_assignments = [a for a in st.session_state.assignments if not a["completed"]]
completed_assignments = [a for a in st.session_state.assignments if a["completed"]]
overdue = [a for a in active_assignments if datetime.strptime(a["due_date"], "%Y-%m-%d").date() < datetime.now().date()]

with col1:
    st.metric("📋 Active", len(active_assignments))
with col2:
    st.metric("✅ Completed", len(completed_assignments))
with col3:
    st.metric("🔴 Overdue", len(overdue))

st.divider()

# Sorting options
col_sort1, col_sort2 = st.columns(2)
with col_sort1:
    sort_by = st.selectbox("Sort by", ["Due Date", "Priority", "Subject", "Name"])
with col_sort2:
    filter_status = st.selectbox("Filter", ["Active", "Completed", "All"])

# Filter assignments
if filter_status == "Active":
    display_assignments = [a for a in st.session_state.assignments if not a["completed"]]
elif filter_status == "Completed":
    display_assignments = [a for a in st.session_state.assignments if a["completed"]]
else:
    display_assignments = st.session_state.assignments.copy()

# Sort assignments
if sort_by == "Due Date":
    display_assignments.sort(key=lambda x: x["due_date"])
elif sort_by == "Priority":
    display_assignments.sort(key=lambda x: get_priority_value(x["priority"]), reverse=True)
elif sort_by == "Subject":
    display_assignments.sort(key=lambda x: x["subject"].lower())
else:
    display_assignments.sort(key=lambda x: x["name"].lower())

# Display assignments
if not display_assignments:
    st.info("No assignments found. Add one using the sidebar!")
else:
    for assignment in display_assignments:
        emoji, status, color = get_status_color(assignment["due_date"])

        with st.container():
            col_check, col_info, col_actions = st.columns([0.5, 8, 1.5])

            with col_check:
                completed = st.checkbox(
                    "Done",
                    value=assignment["completed"],
                    key=f"check_{assignment['id']}",
                    label_visibility="collapsed"
                )
                if completed != assignment["completed"]:
                    for a in st.session_state.assignments:
                        if a["id"] == assignment["id"]:
                            a["completed"] = completed
                    save_assignments(st.session_state.assignments)
                    st.rerun()

            with col_info:
                # Assignment header
                priority_badges = {"High": "🔥", "Medium": "⚡", "Low": "📝"}
                title_style = "text-decoration: line-through; color: gray;" if assignment["completed"] else ""

                st.markdown(f"""
                <div style="padding: 10px; border-left: 4px solid {color}; background-color: #f0f2f6; border-radius: 5px; margin-bottom: 10px;">
                    <h4 style="{title_style} margin: 0;">{emoji} {assignment['name']}</h4>
                    <p style="margin: 5px 0; color: #666;">
                        📖 {assignment['subject']} |
                        📅 {assignment['due_date']} ({status}) |
                        {priority_badges[assignment['priority']]} {assignment['priority']} Priority
                    </p>
                    {f"<p style='margin: 5px 0; font-size: 0.9em;'>📝 {assignment['notes']}</p>" if assignment['notes'] else ""}
                </div>
                """, unsafe_allow_html=True)

            with col_actions:
                if st.button("🗑️", key=f"del_{assignment['id']}", help="Delete"):
                    st.session_state.assignments = [a for a in st.session_state.assignments if a["id"] != assignment["id"]]
                    save_assignments(st.session_state.assignments)
                    st.rerun()

# Reminders section
st.divider()
st.subheader("⏰ Upcoming Reminders")

upcoming = [a for a in active_assignments if not a["completed"]]
upcoming.sort(key=lambda x: x["due_date"])

if upcoming:
    for assignment in upcoming[:5]:
        emoji, status, color = get_status_color(assignment["due_date"])
        due_date = datetime.strptime(assignment["due_date"], "%Y-%m-%d").date()
        days_until = (due_date - datetime.now().date()).days

        if days_until < 0:
            reminder_text = f"**OVERDUE by {abs(days_until)} day(s)!**"
        elif days_until == 0:
            reminder_text = "**Due TODAY!**"
        elif days_until == 1:
            reminder_text = "Due tomorrow"
        else:
            reminder_text = f"Due in {days_until} days"

        st.markdown(f"{emoji} **{assignment['name']}** ({assignment['subject']}) - {reminder_text}")
else:
    st.success("No upcoming assignments!")

# Footer
st.divider()
st.caption("Assignment Tracker | Built with Streamlit")
