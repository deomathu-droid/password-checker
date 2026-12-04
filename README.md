# Password Strength Checker

A beginner-friendly Flask website that checks password characteristics and gives improvement tips.

## Features
- Checks length, uppercase, lowercase, numbers, and special characters
- Classifies passwords as Weak, Medium, Strong, or Very Strong
- Displays a live strength meter and improvement tips
- Show/hide password control

## Run on your computer

1. Install Python 3.
2. Open a terminal in this project folder.
3. Install Flask:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the website:

   ```bash
   python app.py
   ```

5. Open this address in your browser:

   `http://127.0.0.1:5000`

## Privacy note
This demo does not save passwords to a database or write them to a file. The password is sent to the local Flask app for checking. Use made-up test passwords only; do not enter a real account password. For a public production website, use HTTPS and perform a security review before deployment.
