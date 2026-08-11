import os
import json
import sqlite3
import math
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'smartcare.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    # Patients table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # Health Metrics & Prediction Logs
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS health_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            glucose REAL NOT NULL,
            blood_pressure REAL NOT NULL,
            cholesterol REAL NOT NULL,
            bmi REAL NOT NULL,
            heart_rate REAL NOT NULL,
            creatinine REAL NOT NULL,
            risk_score REAL NOT NULL,
            risk_level TEXT NOT NULL,
            predicted_condition TEXT NOT NULL,
            recommendation TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    # Appointments Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            doctor_department TEXT NOT NULL,
            appointment_date TEXT NOT NULL,
            time_slot TEXT NOT NULL,
            status TEXT DEFAULT 'Scheduled',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Insert sample records if empty
    cursor.execute('SELECT COUNT(*) FROM health_logs')
    if cursor.fetchone()[0] == 0:
        sample_data = [
            ('Ramesh Kumar', 48, 'Male', 152, 88, 235, 31.2, 79, 1.1, 78.5, 'High', 'Diabetes Mellitus Risk', 'Consult Endocrinologist & regulate diet'),
            ('Priya Sharma', 32, 'Female', 92, 70, 175, 23.4, 72, 0.7, 12.0, 'Low', 'Normal Health Assessment', 'Maintain routine exercise & balanced diet'),
            ('Suresh Nair', 62, 'Male', 185, 95, 280, 29.8, 85, 1.4, 86.2, 'High', 'Cardiovascular Disease Risk', 'Immediate Cardiology consultation & lipid check'),
            ('Anitha Roy', 55, 'Female', 128, 85, 210, 28.1, 74, 2.2, 64.0, 'Moderate', 'Renal Function Concern', 'Consult Nephrologist & recheck creatinine'),
            ('Vikram Patel', 29, 'Male', 88, 72, 168, 22.1, 68, 0.8, 8.5, 'Low', 'Normal Health Assessment', 'Optimal vitals recorded')
        ]
        cursor.executemany('''
            INSERT INTO health_logs 
            (patient_name, age, gender, glucose, blood_pressure, cholesterol, bmi, heart_rate, creatinine, risk_score, risk_level, predicted_condition, recommendation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_data)
        
    conn.commit()
    conn.close()

def calculate_ml_risk(age, glucose, bp, cholesterol, bmi, heart_rate, creatinine):
    """
    Simulated Ensemble Machine Learning Classifier based on clinical risk heuristics
    (Logistic Regression + Decision Tree Rules)
    """
    score = 0.0
    
    # Glucose contribution (Normal: < 100, Prediabetes: 100-125, High: > 125)
    if glucose > 140:
        score += 35
    elif glucose > 100:
        score += 18
        
    # Blood Pressure contribution (Normal: < 80, Elevated: 80-89, High: > 90)
    if bp > 90:
        score += 25
    elif bp > 80:
        score += 12
        
    # Cholesterol (Normal: < 200, High: > 240)
    if cholesterol > 240:
        score += 20
    elif cholesterol > 200:
        score += 10
        
    # BMI (Normal: 18.5-24.9, Overweight: 25-29.9, Obese: > 30)
    if bmi >= 30:
        score += 15
    elif bmi >= 25:
        score += 8
        
    # Creatinine (Normal: 0.6 - 1.2)
    if creatinine > 1.5:
        score += 20
    elif creatinine > 1.2:
        score += 10
        
    # Age factor
    if age > 50:
        score += 10
        
    risk_score = min(round(score, 1), 99.9)
    
    if risk_score >= 65:
        risk_level = 'High'
        if glucose > 140:
            predicted_condition = 'High Risk of Diabetes Mellitus'
            recommendation = 'Endocrinology consultation, Fasting Blood Sugar retest, Low GI diet.'
        elif cholesterol > 240 or bp > 90:
            predicted_condition = 'Cardiovascular Risk / Hypertension'
            recommendation = 'Cardiology consultation, ECG test, Low Sodium diet & regular vitals tracking.'
        else:
            predicted_condition = 'Renal / Metabolic Syndrome Risk'
            recommendation = 'Nephrology consultation, Kidney function panel test.'
    elif risk_score >= 35:
        risk_level = 'Moderate'
        predicted_condition = 'Moderate Health Risk Detected'
        recommendation = 'Lifestyle modification, 30 min daily exercise, dietary management & follow-up in 1 month.'
    else:
        risk_level = 'Low'
        predicted_condition = 'Normal Health Profile'
        recommendation = 'Vitals within normal range. Maintain healthy lifestyle and annual wellness checkup.'
        
    return risk_score, risk_level, predicted_condition, recommendation

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

@app.route('/api/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        name = data.get('patient_name', 'Anonymous')
        age = int(data.get('age', 30))
        gender = data.get('gender', 'Male')
        glucose = float(data.get('glucose', 90))
        bp = float(data.get('blood_pressure', 80))
        cholesterol = float(data.get('cholesterol', 180))
        bmi = float(data.get('bmi', 23.5))
        heart_rate = float(data.get('heart_rate', 72))
        creatinine = float(data.get('creatinine', 0.9))
        
        risk_score, risk_level, condition, recommendation = calculate_ml_risk(
            age, glucose, bp, cholesterol, bmi, heart_rate, creatinine
        )
        
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO health_logs 
            (patient_name, age, gender, glucose, blood_pressure, cholesterol, bmi, heart_rate, creatinine, risk_score, risk_level, predicted_condition, recommendation)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (name, age, gender, glucose, bp, cholesterol, bmi, heart_rate, creatinine, risk_score, risk_level, condition, recommendation))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'patient_name': name,
            'risk_score': risk_score,
            'risk_level': risk_level,
            'predicted_condition': condition,
            'recommendation': recommendation
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@app.route('/api/logs', methods=['GET'])
def get_logs():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM health_logs ORDER BY id DESC LIMIT 20')
    rows = cursor.fetchall()
    logs = [dict(row) for row in rows]
    conn.close()
    return jsonify({'success': True, 'logs': logs})

@app.route('/api/book_appointment', methods=['POST'])
def book_appointment():
    try:
        data = request.json
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO appointments (patient_name, doctor_department, appointment_date, time_slot)
            VALUES (?, ?, ?, ?)
        ''', (data['patient_name'], data['department'], data['date'], data['time_slot']))
        conn.commit()
        conn.close()
        return jsonify({'success': True, 'message': 'Appointment successfully booked!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

if __name__ == '__main__':
    init_db()
    init_db()
    # Use PORT env var if provided by hosting platforms; bind to 0.0.0.0 for external access
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    print(f"Starting SmartCare AI Server on http://{host}:{port} ...")
    app.run(host=host, port=port, debug=os.environ.get('FLASK_DEBUG', 'False') == 'True')
