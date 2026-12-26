Task Management System API
A Django-based task management system that allows users to manage tasks, assign tasks to other users, track task statuses, and filter tasks.
Project Overview
This project was developed to provide a task management system with user authentication and task assignment capabilities.
Features
- User Authentication: User registration and login.- Task Management: Create, view, update, and delete tasks.- Task Assignment: Assign tasks to other users.- Task Status Management: Change task status to Completed or Pending.- Task Filtering: Filter tasks by status or assigned user.
Technologies Used
- Python- Django- Django REST Framework- SQLite- HTML- CSS- JavaScript
Project Structure
task_management_api/│├── accounts/├── config/├── dashboard/│   ├── static/│   └── templates/├── tasks/│   └── migrations/│├── manage.py├── requirements.txt├── README.md└── .gitignore
Installation and Setup
1. Clone the repository
git clone https://github.com/asmatalebi/task-management-api.gitcd task-management-api
2. Create a virtual environment
python -m venv venv
3. Activate the virtual environment
Windows:
venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Apply database migrations
python manage.py migrate
6. Run the development server
python manage.py runserver
Open the following address in your browser:
http://127.0.0.1:8000/
Project Requirements
The system was developed to meet the following requirements:
1. Users can register and log in.2. Users can create, edit, delete, and view tasks.3. Users can assign tasks to other users.4. Users can change task statuses between Completed and Pending.5. Users can filter tasks by status or assigned user.
Author
Asma Talebi
GitHub: "@asmatalebi" (https://github.com/asmatalebi)
