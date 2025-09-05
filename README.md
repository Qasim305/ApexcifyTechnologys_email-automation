#  Email Automation with Python

This is a small project I built during my internship.  
The goal was to send automated emails to multiple recipients using Python.  
I used Python’s built-in `smtplib` and `email` libraries, along with an HTML template for a nicer design.


##  Features
- Sends emails to multiple recipients at once.
- Uses Gmail SMTP (but works with other providers too).
- Includes both plain text and HTML email versions.
- Secure login with Google App Passwords.
- Clean and simple project structure.


##  Project Files
- main.py : main script that sends the emails  
- config.py : email, password, recipients (kept private)  
- email_template.html : HTML design of the email  
- requirements.txt : dependencies (standard library only)  
- README.md : project details  


##  How to Run
1. Make sure you have Python 3 installed.  

2. Install requirements:
   ```bash
   pip install -r requirements.txt
