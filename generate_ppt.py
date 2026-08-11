from pptx import Presentation
from pptx.util import Inches, Pt

presentation = Presentation()

slides = [
    {
        'title': 'SmartCare AI: Machine Learning-Based Disease Risk Prediction',
        'content': [
            'Centre for Distance and Online Education',
            'MCA Project Demo Presentation',
            'SmartCare AI: Intelligent Health Risk Prediction & Patient Management System'
        ]
    },
    {
        'title': 'Project Details',
        'content': [
            'Learner Name: [Your Name]',
            'Register No: 92XXXXXXXXXX',
            'Course: MCA Project Work',
            'Faculty Advisor: Dr. T. Marimuthu'
        ]
    },
    {
        'title': 'Abstract',
        'content': [
            'SmartCare AI evaluates clinical parameters such as glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine.',
            'It predicts disease risk levels (Low / Moderate / High) and provides actionable clinical recommendations.',
            'The system stores patient records in SQLite and supports specialist appointment booking.'
        ]
    },
    {
        'title': 'Introduction',
        'content': [
            'Automates disease risk assessment using a Flask web application.',
            'Reduces manual clinical evaluation time and improves EHR maintenance.',
            'Designed for healthcare providers and patient self-assessment.'
        ]
    },
    {
        'title': 'System Architecture',
        'content': [
            'Front end: HTML5, CSS3, JavaScript',
            'Back end: Python Flask',
            'Database: SQLite',
            'Visualization: Chart.js'
        ]
    },
    {
        'title': 'Modules',
        'content': [
            '1. UI Module for patient data collection',
            '2. ML Risk Inference Engine',
            '3. EHR Log Module',
            '4. Appointment Booking Module',
            '5. Analytics Dashboard'
        ]
    },
    {
        'title': 'How It Works',
        'content': [
            'Patient enters vitals and clinical data.',
            'Flask backend calculates risk score and classification.',
            'Results are stored in SQLite and shown on the dashboard.',
            'Appointment booking is available for follow-up care.'
        ]
    },
    {
        'title': 'Sample Demo',
        'content': [
            'Enter values for Glucose, BP, Cholesterol, BMI, Heart Rate, Creatinine.',
            'Click Run Machine Learning Risk Assessment.',
            'Review predicted condition and recommendations.'
        ]
    },
    {
        'title': 'Conclusion',
        'content': [
            'SmartCare AI supports early diagnosis and clinical decision support.',
            'It is a scalable MCA application with practical healthcare utility.',
            'Future enhancements include cloud deployment and medical imaging integration.'
        ]
    },
    {
        'title': 'Thank You',
        'content': [
            'Questions?',
            'Demo the application at http://127.0.0.1:5000'
        ]
    }
]

for slide_data in slides:
    slide_layout = presentation.slide_layouts[1]
    slide = presentation.slides.add_slide(slide_layout)
    title = slide.shapes.title
    body = slide.placeholders[1]
    title.text = slide_data['title']
    text_frame = body.text_frame
    text_frame.clear()
    for idx, paragraph_text in enumerate(slide_data['content']):
        if idx == 0:
            paragraph = text_frame.paragraphs[0]
            paragraph.text = paragraph_text
        else:
            paragraph = text_frame.add_paragraph()
            paragraph.text = paragraph_text
        paragraph.font.size = Pt(18)
        paragraph.level = 0

output_path = r'C:\Users\suba\mca_smartcare_project\SmartCare_AI_MCA_Presentation.pptx'
presentation.save(output_path)
print(output_path)
