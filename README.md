# 👥 User Management System


_The goal of this project is to develop a robust user management system using FastAPI, Streamlit, SQLAlchemy, and MySQL for efficient CRUD operations and an interactive web interface._  


---

## 📌 Table of Contents
- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#tools--technologies">Tools & Technologies</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#key-insights">Key Insights</a>
- <a href="#dashboard">Dashboard</a>
- <a href="#how-to-run-this-project">How to Run This Project</a>
- <a href="#final-conclusion">Final Conclusion</a>
- <a href="#future-work">Future Work</a>
- <a href="#author--contact">Author & Contact</a>

---
<h2><a class="anchor" id="overview"></a>Overview</h2>

This project is a user management application built with a FastAPI backend and a Streamlit frontend. It provides a full-stack solution for performing standard CRUD (Create, Read, Update, Delete) operations on user data stored in a MySQL database.

---
<h2><a class="anchor" id="business-problem"></a>Business Problem</h2>

Many organizations lack a simple, centralized system to manage and track user information. This leads to inefficient data handling, scattered records, and potential data integrity issues. This project aims to:
- Provide a single source of truth for user data
- Streamline user management with a user-friendly interface
- Ensure data integrity through controlled CRUD operations
- Demonstrate a robust, scalable architecture using modern tools like FastAPI and Streamlit


---

<h2><a class="anchor" id="tools--technologies"></a>Tools & Technologies</h2>

- MYSQL 
- FastAPI
- Streamlit
- SQLAlchemy
- Pydantic
- PyMySQL
- Requests
- Uvicorn
- Pandas
- Postman
- GitHub

---
<h2><a class="anchor" id="project-structure"></a>Project Structure</h2>

```
fastapi-streamlit-user-management-mysql-python/
│
├── README.md
├── .gitignore
├── requirements.txt
├── User Management System Report.pdf
│
├── images/                  # APIs and Streamlit frontend screenshots
│   
│
├── scripts/                    # FastAPI backend and Streamlit frontend
│   ├── main.py
│   └── app.py
│
├── dashboard/                  # Streamlit frontend dashboard file
│   └── STREAMLIT_UI.png
```

---

<h2><a class="anchor" id="key-insights"></a>Key Insights</h2>

- Provide a single source of truth for user data
- Streamline user management with a user-friendly interface
- Ensure data integrity through controlled CRUD operations
- Demonstrate a robust, scalable architecture using modern tools like FastAPI and Streamlit


---
<h2><a class="anchor" id="dashboard"></a>Dashboard</h2>

Streamlit Dashboard shows:
- Lets you view all users in a table
- Allows you to add, update, and delete users easily
- Shows success/error messages for each action
- Provides a simple and interactive web interface for the User Management System

![User Management System Dashboard](dashboard/STREAMLIT_UI.png)

---
<h2><a class="anchor" id="how-to-run-this-project"></a>How to Run This Project</h2>

1. Clone the repository:
```bash
git clone https://github.com/yourusername/fastapi-streamlit-user-management-mysql-python.git
```
2. Create and activate a virtual environment:
```bash
# Windows
python -m venv venv        #create virtual environment
venv\Scripts\activate      #activate the virtual environment

```
3. Install dependencies:
``` bash
   pip install -r requirements.txt
```
4. Start the FastAPI backend:
```bash
   uvicorn main:app --reload
```
5. Start the Streamlit frontend
```bash
   streamlit run app.py
```

---
<h2><a class="anchor" id="final-conclusion"></a>Final Conclusion</h2>

- Successfully built a full-stack User Management System with FastAPI, Streamlit, and MySQL
- Able to add, view, update, and delete users through the Streamlit dashboard and API
- Real-time feedback messages confirm actions (success or failure)
- Interactive table displays all users in a clean and readable format

---

<h2><a class="anchor" id="future-work"></a>Future Work</h2>

- Add user authentication and role-based access to secure the system
- Integrate email notifications for user actions like addition, updates, or deletion
- Add search and filter functionality to easily find users in the dashboard
- Add export/import features (CSV/Excel) for user data
- Deploy the project on cloud platforms (AWS, Heroku, or Azure) for live access

---
<h2><a class="anchor" id="author--contact"></a>Author & Contact</h2>

**Vinod Kumar Prajapat**  
software Developer  
📧 Email: vinodkumarpr21@gmail.com 
🔗 [LinkedIn](https://www.linkedin.com/in/vinod-kumar-prajapat/)  
