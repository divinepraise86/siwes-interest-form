from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

# Database initialization
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS siwes_interests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            university TEXT NOT NULL,
            department TEXT NOT NULL,
            level TEXT NOT NULL,
            siwes_start_period TEXT NOT NULL,
            siwes_duration TEXT NOT NULL,
            preferred_training TEXT NOT NULL,
            laptop_availability TEXT NOT NULL,
            can_attend_abuja TEXT NOT NULL,
            expectations TEXT,
            referral_name TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

@app.route('/', methods=['GET', 'POST'])
def index():
    success = False
    if request.method == 'POST':
        # Safely extract form data
        data = (
            request.form.get('full_name'),
            request.form.get('email'),
            request.form.get('phone'),
            request.form.get('university'),
            request.form.get('department'),
            request.form.get('level'),
            request.form.get('siwes_start_period'),
            request.form.get('siwes_duration'),
            request.form.get('preferred_training'),
            request.form.get('laptop_availability'),
            request.form.get('can_attend_abuja'),
            request.form.get('expectations', ''),
            request.form.get('referral_name', '')
        )

        # Insert into database
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO siwes_interests (
                full_name, email, phone, university, department, level, 
                siwes_start_period, siwes_duration, preferred_training, 
                laptop_availability, can_attend_abuja, expectations, referral_name
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', data)
        conn.commit()
        conn.close()
        
        success = True

    return render_template('index.html', success=success)

if __name__ == '__main__':
    # Run the Flask app in debug mode
    app.run(debug=True)