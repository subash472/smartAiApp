from docx import Document
from pathlib import Path

report_path = Path(__file__).resolve().parent / 'SmartCare_AI_Project_Report.docx'

doc = Document()
doc.add_heading('SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System', 0)

doc.add_paragraph('Student Name: Subhash E')
doc.add_paragraph('Register Number: 9224116090')
doc.add_paragraph('Course: Master of Computer Applications (MCA)')
doc.add_paragraph('Guide: Mrs. P. Sathiyabama')
doc.add_paragraph('Academic Year: 2024 - 2026')

doc.add_heading('Abstract', level=1)
doc.add_paragraph('SmartCare AI is a healthcare risk prediction and patient management web application developed using Python, Flask, SQLite, and web technologies. The system is designed to collect patient health parameters such as glucose level, blood pressure, cholesterol, BMI, heart rate, and creatinine values, and then predict the disease risk level using a rule-based machine learning evaluation model. The application categorizes the risk as Low, Moderate, or High and provides suitable clinical guidance and recommendations.')

for heading, paragraphs in {
    'Introduction': [
        'Healthcare is one of the most important areas where early diagnosis and preventive care can greatly improve patient outcomes. SmartCare AI addresses this challenge by offering an automated healthcare prediction system that interprets patient vitals and provides an assessment of disease risk.'
    ],
    'Problem Statement': [
        'In many healthcare scenarios, patient information is collected manually and assessed using limited methods. A need exists for a system that can combine clinical records, health metrics, and intelligent classification to assist in early diagnosis and preventive treatment.'
    ],
    'Objectives': [
        '1. To design and develop a healthcare risk prediction system. 2. To collect patient vitals such as glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine. 3. To classify the patient into Low, Moderate, or High risk. 4. To provide recommendations and maintain records in a database.'
    ],
    'System Modules': [
        'The application includes patient input, risk prediction engine, database management, analytics, and appointment scheduling modules.'
    ],
    'Technology Stack': [
        'Frontend: HTML5, CSS3, JavaScript, Chart.js. Backend: Python Flask. Database: SQLite.'
    ],
    'Testing': [
        'The project was validated using functional testing, validation testing, database testing, and integration testing to confirm that the full workflow operates as intended.'
    ],
    'Conclusion': [
        'SmartCare AI is a meaningful MCA project that integrates web development, database management, and healthcare analytics. It helps in identifying health risks early and provides guidance for better patient care.'
    ],
    'Future Scope': [
        'Future enhancements include real medical datasets, advanced machine learning models, cloud deployment, and support for wearable health data.'
    ],
}.items():
    doc.add_heading(heading, level=1)
    for p in paragraphs:
        doc.add_paragraph(p)

# Additional declaration section

doc.add_heading('Declaration', level=1)
doc.add_paragraph('I, Subhash E, bearing Register Number 9224116090, a student of Master of Computer Applications (MCA), declare that this project titled SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System has been developed by me under the guidance of Mrs. P. Sathiyabama and submitted as part of my academic project work.')

doc.save(report_path)
print(f'Created: {report_path}')
