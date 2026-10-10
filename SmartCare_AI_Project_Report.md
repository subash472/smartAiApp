# SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System

# MCA PROJECT REPORT

## TITLE PAGE

Student Name: Subhash E

Register Number: 9224116090

Course: Master of Computer Applications (MCA)

Academic Year: 2024 - 2026

Guide: Mrs. P. Sathiyabama

Project Title: SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System

---

## ACKNOWLEDGEMENT

I would like to express my sincere gratitude to my project guide, Mrs. P. Sathiyabama, for her constant guidance, valuable suggestions, and encouragement throughout the development of this project. Her support helped me understand the objectives clearly and complete the project successfully.

I also thank the faculty members, department staff, and my classmates for their support and motivation. This project would not have been possible without their guidance and cooperation.

---

## 1. ABSTRACT

SmartCare AI is a healthcare risk prediction and patient management web application developed using Python, Flask, SQLite, and web technologies. The system is designed to collect patient health parameters such as glucose level, blood pressure, cholesterol, BMI, heart rate, and creatinine values, and then predict the disease risk level using a rule-based machine learning evaluation model. The application categorizes the risk as Low, Moderate, or High and provides suitable clinical guidance and recommendations.

The project aims to improve early detection of health risks such as diabetes, cardiovascular problems, and kidney-related issues. It provides a user-friendly dashboard for entering patient details, analyzing results, storing medical logs in a database, and scheduling appointments with specialist doctors. The application is implemented as a full-stack web project with an intuitive interface, analytics support, and data persistence.

This report presents the design, implementation, modules, testing methods, and final outcomes of the SmartCare AI system. The project demonstrates how intelligent web-based systems can contribute to preventive healthcare and better healthcare decision-making.

---

## 3. INTRODUCTION

Healthcare is one of the most important areas where early diagnosis and preventive care can greatly improve patient outcomes. With growing health challenges and increasing data from patient monitoring systems, there is a strong need for automated and intelligent tools that can support diagnosis and treatment planning. Manual examination of patient data can be time-consuming and may also lead to errors, especially when multiple health parameters need to be reviewed together.

SmartCare AI addresses this challenge by offering an automated healthcare prediction system that interprets patient vitals and provides an assessment of disease risk. It can assist healthcare professionals and end users in identifying whether a patient is at low, moderate, or high risk based on provided health metrics. The application is particularly useful for academic, clinical, and research-oriented environments where decision support systems are valuable.

The project uses Python Flask for backend logic, SQLite for database management, and HTML/CSS/JavaScript for the front-end interface. It also uses Chart.js for analysis and visualization of health trends. This system not only predicts health risk but also records patient activity and allows appointment scheduling for medical consultation.

---

## 4. PROBLEM STATEMENT

In many healthcare scenarios, patient information is collected manually and assessed using limited and time-consuming methods. Due to the complexity of multiple health indicators, clinicians may not always identify disease risk in time. A need exists for a system that can combine clinical records, health metrics, and intelligent classification to assist in early diagnosis and preventive treatment.

The challenge is to create a system that can:

- accept health input from users,
- evaluate risk parameters efficiently,
- classify risk levels with recommendations,
- store patient logs securely,
- and support follow-up consultation planning.

SmartCare AI was designed to solve these challenges through an automated and user-friendly healthcare application.

---

## 5. OBJECTIVES

The main objectives of the project are:

1. To design and develop a healthcare risk prediction system.
2. To collect patient vitals such as glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine.
3. To analyze the values and classify the patient into Low, Moderate, or High risk.
4. To provide suggestions and recommendations based on the predicted condition.
5. To maintain patient records in a database for future review.
6. To create a dashboard for data visualization and analytics.
7. To allow the user to book appointments with appropriate specialists.

---

## 6. METHODOLOGY

The SmartCare AI application follows a modular architecture. The workflow of the project is as follows:

1. The user enters patient details and health metrics in the form.
2. The Flask backend receives the submitted values.
3. The risk evaluation logic analyzes the data using weighted parameters and pre-defined clinical thresholds.
4. A risk score and severity level are calculated.
5. The predicted condition and recommendation are displayed in the UI.
6. The data is stored in SQLite database tables such as patients and health_logs.
7. Dashboard analytics display trends and summary records.
8. Patients can schedule appointments for follow-up care.

This methodology is simple, practical, and effective for healthcare screening applications.

---

## 7. SYSTEM MODULES

### 7.1 Patient Input Module
This module provides a user-friendly interface where the patient or operator enters relevant health information. The fields include age, gender, glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine.

### 7.2 Risk Prediction Engine
This is the core module of the system. It evaluates the received clinical values and calculates a risk score. Depending on the score, the system labels the health condition as Low, Moderate, or High risk and recommends a suitable action.

### 7.3 Database Module
The system uses SQLite to store patient records and health logs. This ensures that assessment history and patient data are maintained securely for future retrieval and analysis.

### 7.4 Analytics and Visualization Module
The dashboard presents summarized information using charts and statistical values. This gives an overview of patient health and helps in analysis of the recorded data.

### 7.5 Appointment Management Module
This module allows patients to schedule appointments with specialists such as cardiologist, endocrinologist, or nephrologist based on their predicted health status.

---

## 8. TECHNOLOGY STACK

### Frontend
- HTML5
- CSS3
- JavaScript
- Chart.js

### Backend
- Python
- Flask Web Framework

### Database
- SQLite

### Tools
- Visual Studio Code
- Python Package Manager

---

## 9. HARDWARE AND SOFTWARE REQUIREMENTS

### Hardware Requirements
- Processor: Intel Core i3 / i5 or higher
- RAM: 4 GB minimum
- Storage: Minimum 10 GB free disk space
- Display: 1024 x 768 or higher
- Input devices: Keyboard and mouse

### Software Requirements
- Operating System: Windows 10 / Windows 11 / Linux / macOS
- Python 3.x
- Flask
- SQLite
- Browser: Chrome / Edge / Firefox

---

## 10. SYSTEM ARCHITECTURE

The architecture of SmartCare AI is based on a simple client-server model:

- Client Layer: User interacts with the HTML interface.
- Application Layer: Flask backend receives requests and processes the logic.
- Analytics Layer: Risk engine calculates score and condition.
- Data Layer: SQLite stores patient and health records.
- Presentation Layer: Results and charts are displayed to the user.

This layered structure keeps the project modular, easy to maintain, and scalable for future improvements.

---

## 11. WORKFLOW

1. User opens the application in the browser.
2. User enters the patient health details.
3. Application validates the inputs.
4. Data is sent to the Flask API.
5. Risk engine evaluates the patient status.
6. Risk level, predicted condition, and recommendation are generated.
7. Results are saved in the database.
8. User can view dashboard trends and book doctor appointments.

---

## 12. SAMPLE APPLICATION FUNCTIONALITY

The SmartCare AI application allows a user to:

- input symptoms-related health metrics,
- calculate risk scores,
- observe the health status category,
- review recommendations,
- maintain historical logs,
- and schedule follow-up consultation.

A sample patient record may generate a High risk result for diabetes or cardiovascular condition, whereas healthy readings may generate a Low risk output.

---

## 13. TESTING

Testing is an important part of this project to ensure reliability and stability. The following testing methods were considered:

### Functional Testing
The system was checked to verify that the form fields accept valid values and the prediction output is shown correctly.

### Validation Testing
The project was tested for missing or invalid entries to ensure the application handles them properly.

### Database Testing
The SQLite database was checked to verify that patient records and health logs are stored and retrieved accurately.

### Integration Testing
The interaction between the front end, Flask backend, and database was tested to ensure the full workflow works as intended.

---

## 14. RESULTS AND DISCUSSION

The SmartCare AI project successfully demonstrates an intelligent healthcare prediction system. It gives quick results and recommendations based on user-provided health parameters. The application reduces manual effort and supports preventive healthcare. It also provides a useful academic platform to understand machine learning, Flask development, database connectivity, and analytics in a practical application.

The project is effective for academic demonstration due to its simple design, functional implementation, and real-world relevance.

---

## 15. CONCLUSION

SmartCare AI is a meaningful MCA project that integrates web development, database management, and healthcare analytics. The application helps in identifying health risks early and provides guidance for better patient care. It is a practical solution that demonstrates the value of technology in the healthcare domain.

This project not only showcases technical skills but also emphasizes the importance of creating useful applications for society. It provides a strong foundation for future enhancements such as cloud deployment, wider datasets, and more advanced medical prediction models.

---

## 16. FUTURE SCOPE

The project can be expanded in the future by:

- integrating real medical datasets,
- using advanced machine learning models,
- adding prediction for more diseases,
- connecting with cloud platforms,
- providing mobile app support,
- and incorporating wearable health device data.

Such developments would improve the scope and effectiveness of the system in real healthcare environments.

---

## 17. REFERENCES

1. Flask Documentation - https://flask.palletsproject.com/
2. SQLite Documentation - https://www.sqlite.org/
3. Python Documentation - https://docs.python.org/
4. W3Schools Web Development References
5. Healthcare analytics and risk assessment concepts from public medical guidelines

---

## 18. BONAFIDE CERTIFICATE

KALASALINGAM ACADEMY OF RESEARCH AND EDUCATION
Centre for Distance and Online Education (CDOE)

BONAFIDE CERTIFICATE

Certified that this project report titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" is the bonafide work of Subhash E (Register Number: 9224116090), a student of Master of Computer Applications (MCA), carried out under my supervision and guidance.

This report is submitted in partial fulfillment of the requirements for the MCA project work.

Signature of Guide: ____________________
Name: Mrs. P. Sathiyabama
Designation: Guide / Faculty

Date: ____________________

---

## 19. DECLARATION

I, Subhash E, bearing Register Number 9224116090, a student of Master of Computer Applications (MCA), declare that the project titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" is my original work and has not been submitted previously for the award of any degree or diploma.

I also declare that the project has been carried out under the guidance of Mrs. P. Sathiyabama.

Student Signature: ____________________
Student Name: Subhash E
Register Number: 9224116090
Date: ____________________

---

## 20. GUIDE CERTIFICATION

This is to certify that the project titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" has been carried out by Subhash E, Register Number 9224116090, under my guidance and supervision. The work is satisfactory and suitable for submission in partial fulfillment of the requirements for the Master of Computer Applications degree.

Guide Name: Mrs. P. Sathiyabama
Signature: ____________________
Date: ____________________

---

## 21. APPENDIX

The project files include:

- app.py
- templates/
- static/
- dataset/
- smartcare.db
- README.md
- SmartCare_AI_Abstract.pdf
- SmartCare_AI_MCA_Presentation.pptx

The developed project is fully functional and suitable for demonstration and evaluation.
