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

I sincerely thank my project guide, Mrs. P. Sathiyabama, for her valuable guidance, encouragement, and support throughout the development of this project. Her constant feedback and expert advice helped me gain a better understanding of the project and successfully complete the work.

I am also grateful to my faculty members, parents, and friends for their motivation and support during the project period. Their cooperation made this work possible.

---

## TABLE OF CONTENTS

1. Abstract
2. Introduction
3. Problem Statement
4. Objectives
5. Methodology
6. System Modules
7. Technology Stack
8. Hardware and Software Requirements
9. System Architecture
10. Workflow
11. Testing
12. Results and Discussion
13. Conclusion
14. Future Scope
15. References
16. Bonafide Certificate
17. Declaration
18. Guide Certification

---

## 1. ABSTRACT

SmartCare AI is a healthcare risk prediction and patient management web application developed using Python, Flask, SQLite, HTML, CSS, JavaScript, and Chart.js. The system allows users to enter clinical parameters such as blood glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine values. Based on these values, the application evaluates the patient’s health condition and predicts the risk level as Low, Moderate, or High.

The project is designed to support early diagnosis, preventive healthcare, and patient advisory services. It also stores records in a local database and provides recommendations based on the predicted risk. Additionally, the application offers features to book specialist appointments, enabling better follow-up and clinical decision support.

This project reflects the practical implementation of healthcare data analysis and intelligent web-based medical support systems. It is a suitable academic project for the Master of Computer Applications program and demonstrates how software can contribute to real-world healthcare solutions.

---

## 2. INTRODUCTION

The healthcare domain generates a large amount of patient data every day. In many cases, this data is not used effectively for preventive diagnosis. Clinical evaluation often depends on manual processing, which may delay detection of serious diseases. Early diagnosis is essential for reducing the impact of chronic conditions such as diabetes, cardiovascular diseases, and kidney-related issues.

SmartCare AI aims to solve this problem by developing an automated healthcare prediction system. The system can evaluate patient vitals and classify health risks using visual and rule-based logic. It is designed for academic and practical use, making it suitable for MCA project demonstration.

The application is built using the Flask framework for the backend, SQLite for data storage, and HTML/CSS/JavaScript for the frontend interface. It also includes analytics dashboards to represent patient data clearly. This makes the system user-friendly, scalable, and efficient.

---

## 3. PROBLEM STATEMENT

Many healthcare systems still rely on manual checking of patient parameters and diagnosis timing. Such methods may not identify the health risk at the right time, especially when several attributes such as glucose, blood pressure, cholesterol, BMI, and creatinine are involved.

There is a need for an intelligent and automated healthcare system that can:

- accept patient health data,
- evaluate the combined risk factors,
- generate risk levels,
- provide medical recommendations,
- store records in a database,
- and help with follow-up appointments.

SmartCare AI was designed to address these problems by delivering an automated healthcare risk prediction system.

---

## 4. OBJECTIVES

The main objectives of the project are:

1. To develop a healthcare prediction system for disease risk analysis.
2. To collect and evaluate patient health parameters.
3. To classify the patient as Low, Moderate, or High risk.
4. To provide medical guidance based on the predicted condition.
5. To store patient details in a database for future review.
6. To provide analytics and healthcare insights through charts and summary records.
7. To enable appointment booking for better follow-up support.

---

## 5. METHODOLOGY

The project follows a simple and structured development approach:

1. User enters patient health metrics through an online form.
2. The data is sent to the Flask backend.
3. The risk calculation engine processes the values using rule-based logic.
4. The system calculates risk score and predicted condition.
5. Recommendations are displayed to the user.
6. Health data is stored in the SQLite database.
7. Dashboard and appointment modules display the results and allow follow-up actions.

This approach ensures the application remains simple, effective, and easy to understand for demonstration and evaluation.

---

## 6. SYSTEM MODULES

### 6.1 Patient Input Module
This module collects the patient’s age, gender, glucose level, blood pressure, cholesterol, BMI, heart rate, and creatinine values.

### 6.2 Risk Prediction Engine
This is the core logic of the system. It evaluates the health metrics and produces a risk score, a risk level, and recommendations.

### 6.3 Database Management Module
The SQLite database stores patient records, previous logs, and system-generated results.

### 6.4 Analytics Module
This module provides charts and summaries to represent risk trends and health data.

### 6.5 Appointment Management Module
This module allows the user to book medical consultations based on the predicted health condition.

---

## 7. TECHNOLOGY STACK

### Front End
- HTML5
- CSS3
- JavaScript
- Chart.js

### Back End
- Python
- Flask

### Database
- SQLite

### Tools
- Visual Studio Code
- Python Package Manager

---

## 8. HARDWARE AND SOFTWARE REQUIREMENTS

### Hardware Requirements
- Processor: Intel Core i3 or higher
- RAM: 4 GB minimum
- Storage: At least 10 GB free space
- Input devices: Keyboard and mouse
- Monitor: 1024 x 768 or above

### Software Requirements
- Operating System: Windows 10/11, Linux, or macOS
- Python 3.x
- Flask framework
- SQLite database
- Modern browser

---

## 9. SYSTEM ARCHITECTURE

The SmartCare AI system follows a client-server architecture. The browser acts as the client interface where the patient enters values. The Flask application acts as the server-side component that receives the requests and processes the logic. The database stores patient and health record information. In this way, the project is divided into clear functional layers:

- Client Layer
- Application Layer
- Data Layer
- Analytics Layer

This design makes the system modular and easier to maintain.

---

## 10. WORKFLOW

The workflow of the system is as follows:

1. The user opens the application.
2. The user enters the required clinical values.
3. The data is validated and processed.
4. The prediction logic computes the risk score.
5. The system displays the predicted condition and recommendation.
6. The result is stored in the database.
7. The analytics section displays trends and reports.
8. The user may schedule a specialist appointment if needed.

---

## 11. TESTING

Testing plays an important role in confirming the reliability of a software project. The SmartCare AI application was tested using several techniques.

### Functional Testing
This tested whether the application accepted valid user inputs and produced correct outputs.

### Validation Testing
This tested invalid or missing values to ensure the system responded properly.

### Database Testing
This checked whether patient records and logs were stored correctly in the SQLite database.

### Integration Testing
This verified the coordination between the frontend, backend, and database modules.

---

## 12. RESULTS AND DISCUSSION

The SmartCare AI application successfully produces risk predictions based on patient vitals. It helps in early assessment and encourages preventive healthcare decisions. The system is simple to use, visually clear, and functional for academic demonstration. It also shows how healthcare data can be managed and analyzed using modern web technologies.

The project is effective because it combines real-world healthcare needs with basic machine learning concepts and web-based software design.

---

## 13. CONCLUSION

SmartCare AI is a practical and useful project that shows how software can create value in the healthcare domain. It merges healthcare analytics, patient management, and intelligent prediction into a single system. The project demonstrates the ability to build a complete solution using Python, Flask, SQLite, and web technologies.

The project has strong educational value and can be extended further in the future with more advanced analytics, real datasets, and cloud deployment.

---

## 14. FUTURE SCOPE

The project can be expanded in several ways:

- Use real medical datasets and advanced machine learning models
- Add more disease types and patient categories
- Integrate with cloud-based storage and web hosting
- Develop a mobile-friendly patient interface
- Support wearable health device monitoring
- Add automatic SMS or email alerts to patients and doctors

These improvements would make the application more useful for real healthcare organizations.

---

## 15. REFERENCES

1. Flask Documentation - https://flask.palletsproject.com/
2. SQLite Documentation - https://www.sqlite.org/
3. Python Documentation - https://docs.python.org/
4. W3Schools - HTML, CSS, JavaScript tutorials
5. Healthcare analytics and disease risk concepts from public medical resources

---

## 16. BONAFIDE CERTIFICATE

KALASALINGAM ACADEMY OF RESEARCH AND EDUCATION
Centre for Distance and Online Education (CDOE)

BONAFIDE CERTIFICATE

Certified that this project report titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" is the bonafide work of Subhash E (Register Number: 9224116090), a student of Master of Computer Applications (MCA), carried out under my supervision and guidance.

This report is submitted in partial fulfillment of the requirements for the MCA project work.

Signature of Guide: ____________________
Name: Mrs. P. Sathiyabama
Designation: Faculty Guide

Date: ____________________

---

## 17. DECLARATION

I, Subhash E, bearing Register Number 9224116090, a student of Master of Computer Applications (MCA), declare that this project titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" is my original work and has not been submitted previously for the award of any degree or diploma.

I also declare that the project has been carried out under the guidance of Mrs. P. Sathiyabama.

Student Signature: ____________________
Student Name: Subhash E
Register Number: 9224116090
Date: ____________________

---

## 18. GUIDE CERTIFICATION

This is to certify that the project titled "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System" has been carried out by Subhash E, Register Number 9224116090, under my guidance and supervision. The work is satisfactory and suitable for submission in partial fulfillment of the requirements for the Master of Computer Applications degree.

Guide Name: Mrs. P. Sathiyabama
Signature: ____________________
Date: ____________________

---

## 19. APPENDIX

The project files include:

- app.py
- templates/
- static/
- dataset/
- smartcare.db
- README.md
- SmartCare_AI_Abstract.pdf
- SmartCare_AI_MCA_Presentation.pptx

The project was successfully implemented and is ready for demonstration and evaluation.
