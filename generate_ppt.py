from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

project_title = 'SmartCare AI: Machine Learning-Based Disease Risk Prediction & Patient Management System'
student_name = 'Subhash E'
register_no = '9224116090'
course = 'Master of Computer Applications (MCA)'
start_date = 'July 2024'
guide_name = 'Mrs. P. Sathiyabama'

presentation = Presentation()
presentation.slide_width = Inches(13.333)
presentation.slide_height = Inches(7.5)


def add_slide(title, bullet_points, subtitle=None):
    slide = presentation.slides.add_slide(presentation.slide_layouts[1])
    slide.shapes.title.text = title
    text_frame = slide.placeholders[1].text_frame
    text_frame.clear()
    for index, item in enumerate(bullet_points):
        if index == 0:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()
        p.text = item
        p.level = 0
        p.font.size = Pt(20)
        if subtitle and index == 0:
            p.alignment = PP_ALIGN.LEFT

    if subtitle:
        slide.shapes.add_textbox(Inches(0.7), Inches(0.9), Inches(11), Inches(0.5)).text = subtitle

slides = [
    {
        'title': project_title,
        'content': [
            'MCA Project Presentation',
            'Student Name: Subhash E',
            'Register No: 9224116090',
            'Course: MCA',
            'Guide: Mrs. P. Sathiyabama'
        ]
    },
    {
        'title': 'Student Details',
        'content': [
            f'Name: {student_name}',
            f'Register Number: {register_no}',
            f'Course: {course}',
            f'Started in: {start_date}',
            f'Guide: {guide_name}'
        ]
    },
    {
        'title': 'Project Overview',
        'content': [
            'SmartCare AI is a healthcare web application that predicts disease risk using patient vitals and clinical metrics.',
            'The system helps in early diagnosis, clinical recommendations, and patient monitoring.',
            'It is designed for a practical MCA project with real-world healthcare application.',
            'The application uses Flask, SQLite, HTML, CSS, JavaScript, and Chart.js.'
        ]
    },
    {
        'title': 'Problem Statement',
        'content': [
            'Healthcare decision-making often depends on manual analysis of patient records and vital health parameters.',
            'Delayed diagnosis may lead to severe health risks and poor treatment planning.',
            'There is a need for an automated system that identifies risk levels and supports timely intervention.',
            'SmartCare AI addresses this requirement with an intelligent risk prediction workflow.'
        ]
    },
    {
        'title': 'Objectives',
        'content': [
            'To collect patient health parameters safely and efficiently.',
            'To predict risk levels using a practical medical rule-based ML logic.',
            'To store patient health records for future review and tracking.',
            'To provide recommendations and support specialist appointment scheduling.'
        ]
    },
    {
        'title': 'Abstract',
        'content': [
            'This project develops an intelligent healthcare risk prediction system that analyses glucose, blood pressure, cholesterol, BMI, heart rate, and creatinine values.',
            'The app classifies health conditions as Low, Moderate, or High risk and recommends suitable actions.',
            'The web-based system enhances early diagnosis, patient self-awareness, and better clinical support.',
            'It demonstrates a real-world use case of AI in the healthcare domain.'
        ]
    },
    {
        'title': 'System Modules',
        'content': [
            'Patient Data Input Module: collects health metrics from users.',
            'Machine Learning Risk Engine: evaluates risk using weighted clinical factors.',
            'Database Module: stores patient logs and medical history in SQLite.',
            'Appointment Module: schedules doctor consultations based on risk level.',
            'Analytics Dashboard: displays charts and summaries for review.'
        ]
    },
    {
        'title': 'Technology Stack',
        'content': [
            'Frontend: HTML5, CSS3, JavaScript',
            'Backend: Python Flask',
            'Database: SQLite',
            'Visualization: Chart.js',
            'Deployment: Render / local web hosting'
        ]
    },
    {
        'title': 'Workflow',
        'content': [
            '1. User enters clinical parameters into the form.',
            '2. Flask backend calculates patient risk score and risk level.',
            '3. Predicted condition and recommendation are generated.',
            '4. Data is saved in SQLite and displayed in analytics.',
            '5. Users can also book appointments with specialists.'
        ]
    },
    {
        'title': 'Conclusion & Future Scope',
        'content': [
            'SmartCare AI successfully demonstrates how technology can support healthcare decision-making.',
            'The project is effective for academic presentation, practical deployment, and future healthcare research.',
            'Future improvements include cloud hosting, wearable device integration, and more advanced AI models.',
            'This project reflects strong MCA-level software development and healthcare innovation.'
        ]
    },
    {
        'title': 'Thank You',
        'content': [
            'Prepared by: Subhash E',
            'Register Number: 9224116090',
            'Course: MCA',
            'Guide: Mrs. P. Sathiyabama',
            'Project: SmartCare AI'
        ]
    }
]

for slide_data in slides:
    slide = presentation.slides.add_slide(presentation.slide_layouts[1])
    slide.shapes.title.text = slide_data['title']
    text_frame = slide.placeholders[1].text_frame
    text_frame.clear()
    for idx, paragraph_text in enumerate(slide_data['content']):
        if idx == 0:
            paragraph = text_frame.paragraphs[0]
        else:
            paragraph = text_frame.add_paragraph()
        paragraph.text = paragraph_text
        paragraph.level = 0
        paragraph.font.size = Pt(20)

output_dir = Path(__file__).resolve().parent
out_path = output_dir / 'SmartCare_AI_MCA_Presentation_Subhash.pptx'
presentation.save(str(out_path))
print(f'Created: {out_path}')
