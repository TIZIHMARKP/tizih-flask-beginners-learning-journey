
<div align="center">
  <img src="https://flask.palletsprojects.com/en/stable/_static/flask-vertical.png" alt="Flask" width="200">
</div>

<p align="center">
  <img src="https://raw.githubusercontent.com/pallets/flask/refs/heads/stable/docs/_static/flask-horizontal.svg" alt="Flask" width="200">
</p>

<p align="center">
  <img src="https://github.com/devicons/devicon/blob/master/icons/flask/flask-original-wordmark.svg" alt="Flask" width="200">
</p>

<p align="center">
  <img src="https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Flask_logo.svg/460px-Flask_logo.svg.png" alt="Flask" width="200">
</p>

# Flask Learning Journey - My Complete Tutorial Project

Welcome to my Flask learning repository! This project documents my journey through a comprehensive Flask tutorial where I built multiple web beginners applications from scratch. I started from setting up virtual environments to implementing authentication and working with databases, I've covered the essential building blocks of Flask development.

## About This Project Repo

This repository contains all the code I wrote while following a complete Flask tutorial series. The main project demonstrates:

- **User Authentication System**: Sign up, login, logout functionality with protected routes
- **Todo List Application**: Create, update, and manage tasks with a clean interface
- **People Directory**: Manage contacts with names, ages, and job information
- **SQLite Database Integration**: Using Flask-SQLAlchemy for data persistence
- **Blueprint Architecture**: Organized code structure using Flask Blueprints

## What I Learned

### 1. Environment Setup
I started by setting up a proper development environment. Creating and activating virtual environments ensured all my project dependencies were isolated and manageable. I learned to install Flask and run my first "Hello World" application. Generating a `requirements.txt` file helped me maintain consistent dependencies across different environments.

### 2. Routes and URL Handling
Understanding Flask's routing system was fundamental. I learned to define routes, handle different HTTP methods, and render HTML templates. Creating dynamic URLs with variable rules helped me build flexible and maintainable applications.

### 3. Form Handling and Data Processing
Working with forms taught me how to handle user input effectively. I practiced both GET and POST requests, validated form data, and learned to process JSON payloads. This laid the foundation for building interactive web applications.

### 4. Static Files and Templates
Organizing static assets like CSS, JavaScript, and images was crucial. I structured my projects with separate folders for static files and templates. Using Jinja2 templates, especially the `base.html` approach with template inheritance, helped me build consistent layouts across multiple pages.

### 5. Sessions and Cookies
Managing user state became possible through sessions and cookies. I learned how to set up session variables, store user data securely, and maintain state between requests. Understanding the difference between session data and cookies helped me implement better user experiences.

### 6. Message Flashing
Providing user feedback through flash messages made my applications more interactive. I implemented success, error, and info messages that display after form submissions and important actions.

### 7. Database Integration and Authentication
This was the most comprehensive part of the tutorial. I:

- Installed and configured Flask-SQLAlchemy for database operations
- Created database models for user management
- Implemented user registration, login, and logout functionality
- Secured routes with login protection
- Used Flask-Login for session management
- Implemented password hashing with Flask-Bcrypt for security
- Created a protected "secret" page only accessible to authenticated users

### 8. Blueprints - Organizing Bigger Applications
Learning about blueprints transformed how I structure my Flask applications. I created:

**Todo Blueprint**: A complete task management system where users can:
- Create new todos with titles and descriptions
- Mark tasks as complete or incomplete
- View all their todos in a clean dashboard
- Track task completion status in the database

**People Blueprint**: A contact management system where users can:
- Add new people with name, age, and job information
- View a list of all saved contacts
- Manage personal connections effectively

## Screenshots

Here are some screenshots from the application:

![Hello World](screenshots/helloWorld.png)
*My first flask landing page of Hello world*

![Session Data](screenshots/sessionData.png)
*Learning how to set & get session data*

![User Creation](screenshots/createUser.png)
*Creating user into the database from template file*

![SQLAlchemy Database signup](screenshots/dataBaseSignUP.png) 
*Users signup and login in database SQLAlchemy* 

![Flask Migrations](screenshots/flaskMigrate.png)
*Running Migrations in Flask*

![Learning from Errors](screenshots/errors-ginger.png)
*Learning from Errors and mistakes, thereby gaining experience*

## Technologies Used

- **Flask**: Web framework
- **Flask-SQLAlchemy**: ORM for database operations
- **Flask-Login**: User session management
- **Flask-Bcrypt**: Password hashing
- **SQLite**: Development database
- **Jinja2**: Template engine
- **HTML/CSS/JavaScript**: Front-end technologies

## Project Structure

The application is organized using Flask Blueprints, keeping different features separate and maintainable:

- **Core Blueprint**: Handles main routes and authentication
- **Todo Blueprint**: Manages task-related functionality
- **People Blueprint**: Handles contact management

Each blueprint contains its own routes, templates, and static files, making the application modular and easy to extend.

## Installation and Setup

If you want to run this project locally:

1. Clone this repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment
4. Install dependencies: `pip install -r requirements.txt`
5. Set up the database: `flask db upgrade`
6. Run the application: `python run.py`

## Key Takeaways

This tutorial taught me the fundamentals of Backend web development with Flask. Beyond just syntax and functions, I learned:

- How to structure real-world Flask applications
- Best practices for user authentication and security
- Organizing code with blueprints for scalability
- Working with databases and managing migrations
- Building interactive, user-friendly web interfaces

## Acknowledgments

I completed this tutorial on YouTube (Neuralink Channel) and documented my learning journey here. The hands-on practice with real projects helped me understand Flask deeply and gave me confidence to build my own applications.

## Future Improvements

Now that I have this foundation, I plan to:
- Deploy this application to a cloud platform
- Add more features like profile pictures and email notifications
- Implement RESTful APIs for mobile applications
- Add testing and improve code documentation
- Explore Flask extensions for additional functionality

---

*This project represents my learning journey with Flask. Feel free to explore the code and reach out with any questions!*

*Tizih Mark-PrinceWill || Mark-Prince || PrinceWill || Prince Mark. Today 22nd Jully 2026*