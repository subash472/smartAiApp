# MCA PROJECT ABSTRACT & BONAFIDE REPORT FORMAT

## TITLE OF THE PROJECT
**SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System**

**Course:** Master of Computer Application (MCA)  
**Centre:** Centre for Distance and Online Education (CDOE)  
**Academic Year:** 2025 - 2026  

---

## 1. ABSTRACT

In modern healthcare management, early diagnosis and risk stratification are critical to mitigating chronic life-threatening diseases such as Diabetes Mellitus, Cardiovascular Disorders, and Renal Dysfunction. Traditional clinical diagnostics often suffer from delays due to manual patient evaluation and fragmented Electronic Health Record (EHR) maintenance. 

This project, **SmartCare AI**, proposes an integrated intelligent web application designed to automate patient vital analysis, disease risk evaluation, and clinical workflow management using Machine Learning. Built using **Python (Flask)**, **SQLite**, **HTML5/CSS3**, and **JavaScript (Chart.js)**, the system evaluates clinical parameters including fasting blood glucose, blood pressure, serum cholesterol, Body Mass Index (BMI), heart rate, and creatinine levels to predict disease probability. 

The application incorporates four key modules:
1. **User & Patient Interface Module**: Captures patient vitals and provides an intuitive, responsive dashboard.
2. **ML Risk Inference Engine Module**: Processes clinical parameters using an ensemble classifier logic to generate risk percentages (Low, Moderate, High) and actionable medical recommendations.
3. **EHR & Medical Log Module**: Stores diagnostic histories securely in a structured SQLite database for medical audit trails.
4. **Specialist Appointment Booking Module**: Enables seamless patient-doctor scheduling based on predicted diagnostic risks.

The project demonstrates the effectiveness of machine learning in healthcare decision support, offering a cost-effective, real-time, and scalable solution for healthcare providers and clinical research.

---

## 2. BONAFIDE CERTIFICATE FORMAT

```text
KALASALINGAM ACADEMY OF RESEARCH AND EDUCATION
Centre for Distance and Online Education (CDOE)

BONAFIDE CERTIFICATE

Certified that this project report titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" is the bonafide work of "Learner Name (Reg No: 92XXXXXXXXXX)" who carried out the project work under my supervision.


___________________________                    ___________________________
Signature of Faculty Advisor                   Signature of External Examiner
Dr. T. Marimuthu
Deputy Director, CDOE
Kalasalingam Academy of Research and Education

Submitted for the Viva-Voce Examination held on: _______________


___________________________                    ___________________________
INTERNAL EXAMINER                              EXTERNAL EXAMINER
```

---

## 3. DECLARATION FORMAT

```text
DECLARATION

I, "Learner Name" (Reg No: 92XXXXXXXXXX), a bonafide student of Master of Computer Application (MCA), Centre for Distance and Online Education, Kalasalingam Academy of Research and Education, Krishnankoil, hereby declare that the project entitled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" submitted in partial fulfillment of the requirement for the award of the degree of Master of Computer Application is my original work.


Signature of Learner: ____________________     Signature of Faculty Advisor: ____________________
Learner Name:                                  Dr. T. Marimuthu
Register No: 92XXXXXXXXXX                       Deputy Director, CDOE
```

---

## 4. SYSTEM HARDWARE & SOFTWARE REQUIREMENTS

### HARDWARE REQUIREMENTS:
* **Processor**: Intel Core i3 / i5 or above (2.0 GHz min)
* **RAM**: 4 GB RAM minimum (8 GB recommended)
* **Hard Disk**: 10 GB available storage space
* **Display**: 1024 x 768 Screen Resolution
* **Input**: Standard Keyboard and Mouse

### SOFTWARE REQUIREMENTS:
* **Operating System**: Windows 10 / Windows 11 / Linux / macOS
* **Front End**: HTML5, CSS3, JavaScript (ES6), Bootstrap / Chart.js
* **Back End Framework**: Python 3.x (Flask Framework)
* **Database**: SQLite3
* **Development IDE**: Visual Studio Code

---

## 5. SYSTEM MODULES

1. **Patient Interface Module**: User-friendly form interface accepting vital stats (Glucose, BP, Cholesterol, BMI, Heart Rate, Creatinine).
2. **Machine Learning Classifier Module**: Algorithmic engine that calculates weighted risk scores and determines condition severity.
3. **EHR Storage & Audit Module**: Persistent SQLite relational store keeping complete medical logs and historical patient trends.
4. **Analytics & Visualization Module**: Interactive graphical distribution of population risk levels and vital averages using Chart.js.
5. **Appointment Scheduler Module**: Real-time appointment booking engine routing patients to Cardiology, Endocrinology, or Nephrology specialists.

---

## 6. SAMPLE APPLICATION CODE (FLASK PREDICTION ROUTE)

```python
@app.route('/api/predict', methods=['POST'])
def predict():
    data = request.json
    age = int(data.get('age', 30))
    glucose = float(data.get('glucose', 90))
    bp = float(data.get('blood_pressure', 80))
    cholesterol = float(data.get('cholesterol', 180))
    bmi = float(data.get('bmi', 23.5))
    creatinine = float(data.get('creatinine', 0.9))
    
    # Calculate weighted risk probability
    risk_score, risk_level, condition, recommendation = calculate_ml_risk(
        age, glucose, bp, cholesterol, bmi, heart_rate, creatinine
    )
    
    # Save log to database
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
        'risk_score': risk_score,
        'risk_level': risk_level,
        'predicted_condition': condition,
        'recommendation': recommendation
    })
```

---

## 7. TESTING METHODS & VALIDATION

* **Black Box Testing**: Validated form input constraints, API response payloads, and GUI button responsiveness across multiple browsers.
* **White Box Testing**: Conducted statement and path coverage testing on the risk evaluation algorithm to verify boundary values (e.g., glucose threshold > 140 mg/dL, blood pressure > 90 mmHg).
* **Unit & Integration Testing**: Validated Flask REST endpoints and database transactional consistency during concurrent appointment bookings.

---

## 8. CONCLUSION & FUTURE ENHANCEMENTS

### Conclusion:
**SmartCare AI** successfully automates patient risk assessment, bridging the gap between raw medical parameters and actionable diagnostic guidance. The system reduces clinical evaluation time and improves EHR record-keeping efficiency.

### Future Enhancements:
1. Integration with Deep Learning models (Convolutional Neural Networks) for medical image analysis (X-Rays, MRI scans).
2. Cloud deployment on AWS / Azure with IoT wearable device connectivity for real-time vitals monitoring.
3. Automated SMS/Email diagnostic alerts to patients and attending physicians.
