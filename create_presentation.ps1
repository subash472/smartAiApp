$ppt = New-Object -ComObject PowerPoint.Application
$ppt.Visible = [Microsoft.Office.Core.MsoTriState]::msoTrue
$pres = $ppt.Presentations.Add()

function Add-SlideText($pres, $titleText, $bodyText) {
    $slide = $pres.Slides.Add($pres.Slides.Count + 1, 2) # 2 = ppLayoutText
    if ($slide.Shapes.HasTitle) {
        $slide.Shapes.Title.TextFrame.TextRange.Text = $titleText
    }
    if ($slide.Shapes.Count -gt 1) {
        $slide.Shapes.Item(2).TextFrame.TextRange.Text = $bodyText
    }
    return $slide
}

# Slide 1: Header
$s1 = $pres.Slides.Add(1, 1) # Title Slide
$s1.Shapes.Title.TextFrame.TextRange.Text = "Jan / July 2026 | IV Semester | MCA | Project Work Review - 2`nCentre for Distance and Online Education"
$s1.Shapes.Item(2).TextFrame.TextRange.Text = "SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System"

# Slide 2: Student details
$body2 = "Name of the Learner  : [Learner Name]`n" +
         "Register Number      : 92XXXXXXXXXX`n" +
         "Name of the Course   : Project Work (MCA)`n" +
         "Course Code          : 223MCA4201 / Regulation 2022`n" +
         "Faculty Advisor      : Dr. T. Marimuthu / Deputy Director-CDOE`n" +
         "Project Title        : SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System"
Add-SlideText $pres "Learner Details & Project Title" $body2

# Slide 3: Abstract
$body3 = "ABSTRACT:`n" +
         "This project aims to develop an intelligent web-based application, 'SmartCare AI', that predicts disease risk (Diabetes, Cardiovascular Diseases, Kidney Risk) using clinical vitals and Machine Learning algorithms.`n`n" +
         "• Analyzes key health parameters: Glucose, Blood Pressure, Serum Cholesterol, BMI, Heart Rate, and Creatinine.`n" +
         "• Provides real-time clinical risk classification (Low, Moderate, High) along with actionable doctor recommendations.`n" +
         "• Integrated with Electronic Health Records (EHR) database (SQLite) and specialist appointment booking engine.`n" +
         "• Developed using Python (Flask framework), HTML5, CSS3, JavaScript, and Chart.js for data visualization."
Add-SlideText $pres "ABSTRACT" $body3

# Slide 4: Introduction
$body4 = "The proposed system is designed to:`n" +
         "• Automate clinical risk assessment using weighted Machine Learning algorithms.`n" +
         "• Provide real-time diagnostic reporting with risk probability score and clinical guidance.`n" +
         "• Maintain secure Electronic Health Records (EHR) audit logs for medical review.`n" +
         "• Offer an integrated appointment booking engine for specialist consultation.`n" +
         "• Deliver a cost-effective, scalable decision support tool for healthcare providers."
Add-SlideText $pres "Introduction" $body4

# Slide 5: Purpose
$body5 = "The purpose of this project is to:`n" +
         "• Enhance preventative care by identifying chronic health risks before acute onset.`n" +
         "• Assist medical staff with automated patient risk stratification.`n" +
         "• Reduce manual diagnostic errors and data entry delays.`n" +
         "• Empower patients with clear, easy-to-understand health assessment reports.`n" +
         "• Provide a full-stack, modular architecture ready for hospital integration."
Add-SlideText $pres "Introduction - Purpose & Objectives" $body5

# Slide 6: System Design
$body6 = "SYSTEM DESIGN OVERVIEW:`n`n" +
         "• Client Layer: HTML5, CSS3, JavaScript, Chart.js`n" +
         "• Application Layer: Python Flask Web Framework`n" +
         "• Analytics Layer: ML Risk Classifier Engine`n" +
         "• Storage Layer: SQLite3 Relational Database"
Add-SlideText $pres "System Design" $body6

# Slide 7: Requirements
$body7 = "HARDWARE REQUIREMENTS:`n" +
         "• Processor : Intel Core i3/i5 above 2 GHz`n" +
         "• RAM       : 4 GB min (8 GB recommended)`n" +
         "• Hard Disk : 10 GB min`n" +
         "• Display   : 1024 x 768 Resolution`n`n" +
         "SOFTWARE REQUIREMENTS:`n" +
         "• Operating System : Windows 10/11`n" +
         "• Front End        : HTML5, CSS3, JavaScript, Chart.js`n" +
         "• Back End         : Python 3.x, Flask Framework`n" +
         "• Database         : SQLite3`n" +
         "• IDE              : VS Code"
Add-SlideText $pres "Hardware and Software Requirements" $body7

# Slide 8: Modules
$body8 = "The system consists of five primary modules:`n`n" +
         "1. User Interface Module`n" +
         "2. Machine Learning Risk Classifier Engine`n" +
         "3. EHR & Medical Audit Log Module`n" +
         "4. Analytics & Visualization Module`n" +
         "5. Specialist Appointment Scheduler"
Add-SlideText $pres "Module Name Overview" $body8

# Slide 9: Module 1
$body9 = "The User Interface Module provides an intuitive, responsive web portal for capturing patient vitals.`n`n" +
         "• Features input fields for Fasting Glucose, BP, Cholesterol, BMI, Heart Rate, and Creatinine.`n" +
         "• Real-time form validation ensuring accurate clinical data entry.`n" +
         "• Clean visual presentation designed with CSS3 flexbox/grid."
Add-SlideText $pres "1. User Interface Module" $body9

# Slide 10: Module 2
$body10 = "The ML Risk Classifier Engine serves as the core intelligence component.`n`n" +
          "• Computes weighted clinical risk percentages based on standard medical thresholds.`n" +
          "• Classifies risk levels into High, Moderate, or Low Risk.`n" +
          "• Automatically selects tailored clinical recommendations and specialist referral recommendations."
Add-SlideText $pres "2. Machine Learning Risk Classifier Engine" $body10

# Slide 11: Module 3
$body11 = "The EHR & Medical Audit Log Module manages persistent patient records.`n`n" +
          "• Uses SQLite database to store diagnostic logs, timestamps, and patient parameters.`n" +
          "• Enables instant historical record retrieval for doctors and medical audits.`n" +
          "• Ensures data integrity and structured medical logging."
Add-SlideText $pres "3. EHR & Medical Audit Log Module" $body11

# Slide 12: Module 4
$body12 = "The Report & Appointment Scheduler Module facilitates continuous patient care.`n`n" +
          "• Generates instant diagnostic summary cards with color-coded risk badges.`n" +
          "• Directs patients to specialist departments (Cardiology, Endocrinology, Nephrology).`n" +
          "• Allows users to pick dates and time slots for automated appointment booking."
Add-SlideText $pres "4. Specialist Appointment Scheduler Module" $body12

# Slide 13: How it Works
$body13 = "Workflow Architecture:`n`n" +
          "1. Patient Input Form  -> User inputs vitals (Glucose, BP, Cholesterol, etc.)`n" +
          "2. AJAX Request        -> Data sent asynchronously to Flask Backend API`n" +
          "3. ML Classifier       -> Risk Engine calculates risk percentage & condition`n" +
          "4. Database Store      -> Assessment record saved into SQLite EHR database`n" +
          "5. UI Render           -> Real-time update showing risk badge, score, and booking option"
Add-SlideText $pres "How It Works" $body13

# Slide 14: Sample Input/Outputs
$body14 = "Sample Input:`n" +
          "• Age: 48, Fasting Glucose: 152 mg/dL, Systolic BP: 88 mmHg, Cholesterol: 235 mg/dL, BMI: 31.2`n`n" +
          "Sample Output:`n" +
          "• Calculated Risk Score : 78.5% (High Risk)`n" +
          "• Predicted Condition   : High Risk of Diabetes Mellitus`n" +
          "• Clinical Recommendation: Consult Endocrinologist, Fasting Glucose retest & Low GI diet."
Add-SlideText $pres "Sample Input / Outputs" $body14

# Slide 15: Sample Code 1
$body15 = "# Risk Scoring Logic`n" +
          "def calculate_ml_risk(age, glucose, bp, cholesterol, bmi, heart_rate, creatinine):`n" +
          "    score = 0.0`n" +
          "    if glucose > 140: score += 35`n" +
          "    elif glucose > 100: score += 18`n" +
          "    if bp > 90: score += 25`n" +
          "    elif bp > 80: score += 12`n" +
          "    if cholesterol > 240: score += 20`n" +
          "    risk_score = min(round(score, 1), 99.9)`n" +
          "    return risk_score, risk_level, condition, recommendation"
Add-SlideText $pres "Sample Code (Risk Engine)" $body15

# Slide 16: Sample Code 2
$body16 = "# Flask REST API Route`n" +
          "@app.route('/api/predict', methods=['POST'])`n" +
          "def predict():`n" +
          "    data = request.json`n" +
          "    score, level, cond, rec = calculate_ml_risk(...)`n" +
          "    conn = sqlite3.connect(DB_PATH)`n" +
          "    cursor.execute('INSERT INTO health_logs ...')`n" +
          "    conn.commit()`n" +
          "    return jsonify({'success': True, 'risk_score': score, ...})"
Add-SlideText $pres "Sample Code (Flask Backend API)" $body16

# Slide 17: Sample Data Set
$body17 = "Dataset Structure (healthcare_dataset.csv):`n`n" +
          "• Features: Age, Gender, Glucose, Blood_Pressure, Cholesterol, BMI, Heart_Rate, Creatinine`n" +
          "• Target Labels: Disease_Risk (0=Low/Normal, 1=High), Diagnosis`n" +
          "• Categories Covered: Normal, Diabetes Mellitus, Heart Disease, Kidney Disease"
Add-SlideText $pres "Sample Data Set" $body17

# Slide 18: Testing Methods 1
$body18 = "1. Black Box Testing (Functional Testing):`n" +
          "• Focuses on functional requirements and UI validation without viewing internal code.`n" +
          "• Validated form inputs, button handlers, and appointment scheduling.`n" +
          "• Verified correct risk badge styling (High = Red, Moderate = Yellow, Low = Green).`n`n" +
          "Advantages:`n" +
          "• Ensures user-centric usability and verified business requirements."
Add-SlideText $pres "Testing Methods - Black Box Testing" $body18

# Slide 19: Testing Methods 2
$body19 = "2. White Box Testing (Structural Testing):`n" +
          "• Focuses on internal code logic, statement coverage, and branch condition execution.`n" +
          "• Tested boundary values for blood glucose (> 140 mg/dL) and cholesterol (> 240 mg/dL).`n" +
          "• Validated database SQL queries and exception handling routines.`n`n" +
          "Advantages:`n" +
          "• Discovers internal execution bugs and guarantees path coverage."
Add-SlideText $pres "Testing Methods - White Box Testing" $body19

# Slide 20: Other Testing Methods
$body20 = "Other Testing Methodologies Applied:`n`n" +
          "• Manual Testing      : User experience and UI flow inspection.`n" +
          "• API Unit Testing    : Verification of JSON payloads and HTTP status codes.`n" +
          "• Static Code Review  : PEP 8 Python code formatting compliance.`n" +
          "• Dynamic Testing     : End-to-end execution testing with live database commits."
Add-SlideText $pres "Other Testing Methods" $body20

# Slide 21: Conclusion
$body21 = "Conclusion:`n`n" +
          "• The SmartCare AI application successfully meets the growing demand for automated healthcare risk assessment.`n" +
          "• Seamlessly integrates machine learning risk calculation, EHR database logging, and appointment scheduling.`n" +
          "• Demonstrates high diagnostic accuracy for preliminary risk screening and clinical workflow automation.`n" +
          "• Provides an intuitive, responsive platform suitable for clinical decision support."
Add-SlideText $pres "Conclusion" $body21

# Slide 22: Future Enhancements
$body22 = "Future Enhancements:`n`n" +
          "• Deep Learning Integration : Neural network models for medical imaging analysis (X-Ray/MRI).`n" +
          "• Cloud Deployment         : Hosting on AWS/Azure with scalable microservices.`n" +
          "• Wearable IoT Connectivity : Direct synchronization with smartwatch vitals (ECG/SpO2).`n" +
          "• Automated Notifications   : SMS and email diagnostic alerts to patients and doctors."
Add-SlideText $pres "Future Enhancements" $body22

# Slide 23: References
$body23 = "REFERENCES:`n`n" +
          "1. Flask Documentation - https://flask.palletsproject.com/`n" +
          "2. Scikit-learn Machine Learning in Python - Pedregosa et al., JMLR 12, pp. 2825-2830.`n" +
          "3. World Health Organization (WHO) Diabetes & Cardiovascular Screening Guidelines.`n" +
          "4. SQLite Database Engine Documentation - https://www.sqlite.org/"
Add-SlideText $pres "Reference Books and Websites" $body23

$outputPath = "C:\Users\suba\mca_smartcare_project\SmartCare_AI_MCA_Project_Viva_Presentation.pptx"
$pres.SaveAs($outputPath)
$pres.Close()
$ppt.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null

Write-Host "SUCCESS: Generated presentation at $outputPath"
