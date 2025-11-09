# Flask Login Demo
![Success](demo1.png)  
![Access denied](demo2.png)  

This is a simple Flask web app that demonstrates how to use Flask-WTF to build a login form with validation,
styling via Flask-Bootstrap, and routing based on user input. This project is for learning and 
demonstration purposes only — no real authentication is implemented.

## Features

- Email + Password login form using `FlaskForm`
- Validates:
  - Required fields
  - Email format
  - Minimum password length
- Bootstrap integration via `Flask-Bootstrap`
- Conditional route rendering:
  - If credentials match → redirect to `/success`
  - Else → redirect to `/denied`
- Uses CSRF protection via `Flask-WTF`

## Routes

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Homepage with login prompt |
| `/login` | GET, POST | Login form — handles validation and checks credentials |
| `/success` | GET | Shown only when correct credentials are submitted |
| `/denied` | GET | Shown if credentials are incorrect |

## Project Structure

.
├── templates/  
│   ├── base.html  
│   ├── index.html  
│   ├── login.html  
│   ├── success.html  
│   └── denied.html  
├── static/ (optional CSS/JS folders)  
├── main.py  
└── README.md

## How to Run

1. Clone the repo:

   git clone https://github.com/TabasomJebreili/flask-login-demo.git  
   cd flask-login-demo

2. Create virtual environment (optional):

   python -m venv venv  
   source venv/bin/activate

3. Install dependencies:

   pip install flask flask-bootstrap flask-wtf

4. Run the app:

   python main.py

5. Open:

   http://127.0.0.1:5000

## License

MIT
