# Assignment Tracker

A Streamlit web application for tracking assignments with due dates, reminders, and priority sorting.

## Features

- **Add Assignments** - Track assignment name, subject, due date, priority, and notes
- **Due Date Reminders** - Visual color-coded indicators:
  - 🔴 Overdue
  - 🟠 Due Today
  - 🟡 Due Soon (within 3 days)
  - 🟢 On Track
- **Priority Sorting** - Sort by High, Medium, or Low priority
- **Multiple Sort Options** - Sort by due date, priority, subject, or name
- **Filter View** - View active, completed, or all assignments
- **Mark Complete** - Check off assignments when done
- **Persistent Storage** - Assignments saved to JSON file

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/assignment-tracker.git
cd assignment-tracker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the app:
```bash
streamlit run app.py
```

## Usage

1. **Add Assignment**: Use the sidebar form to add new assignments
2. **View Assignments**: Main panel shows all assignments with status indicators
3. **Sort/Filter**: Use dropdowns to sort by different criteria or filter by status
4. **Mark Complete**: Click the checkbox to mark assignments as done
5. **Delete**: Click the trash icon to remove an assignment

## Screenshots

The app displays:
- Dashboard with active, completed, and overdue counts
- Assignment cards with color-coded status
- Upcoming reminders section

## Tech Stack

- Python 3.8+
- Streamlit
- Pandas

## License

MIT License
