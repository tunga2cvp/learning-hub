from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, ListFlowable, ListItem
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

repo = Path(__file__).resolve().parents[1]
out = repo / 'cv' / 'Nguyen-Thanh-Tung-Frontend-Developer-CV.pdf'
try:
    pdfmetrics.registerFont(TTFont('Arial', r'C:\Windows\Fonts\arial.ttf'))
    pdfmetrics.registerFont(TTFont('Arial-Bold', r'C:\Windows\Fonts\arialbd.ttf'))
    base_font = 'Arial'
    bold_font = 'Arial-Bold'
except Exception:
    base_font = 'Helvetica'
    bold_font = 'Helvetica-Bold'

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Name', parent=styles['Title'], fontName=bold_font, fontSize=18, leading=22, spaceAfter=4, textColor=colors.HexColor('#111827')))
styles.add(ParagraphStyle(name='Role', parent=styles['Normal'], fontName=bold_font, fontSize=10.5, leading=13, textColor=colors.HexColor('#374151'), spaceAfter=7))
styles.add(ParagraphStyle(name='Contact', parent=styles['Normal'], fontName=base_font, fontSize=8.5, leading=11, textColor=colors.HexColor('#4b5563'), spaceAfter=8))
styles.add(ParagraphStyle(name='Section', parent=styles['Heading2'], fontName=bold_font, fontSize=10.5, leading=13, textColor=colors.HexColor('#111827'), spaceBefore=8, spaceAfter=4))
styles.add(ParagraphStyle(name='Body', parent=styles['Normal'], fontName=base_font, fontSize=8.7, leading=11.5, alignment=TA_LEFT, textColor=colors.HexColor('#111827')))
styles.add(ParagraphStyle(name='Job', parent=styles['Normal'], fontName=bold_font, fontSize=9.1, leading=11.5, textColor=colors.HexColor('#111827'), spaceBefore=3, spaceAfter=2))
styles.add(ParagraphStyle(name='Meta', parent=styles['Normal'], fontName=base_font, fontSize=8.2, leading=10.5, textColor=colors.HexColor('#6b7280'), spaceAfter=3))
styles.add(ParagraphStyle(name='CvBullet', parent=styles['Normal'], fontName=base_font, fontSize=8.4, leading=10.8, leftIndent=0, textColor=colors.HexColor('#111827')))

story = []
def p(text, style='Body'):
    return Paragraph(text, styles[style])

story.append(p('Nguyen Thanh Tung', 'Name'))
story.append(p('Frontend Developer | Angular, TypeScript, Design Systems, Micro Frontends', 'Role'))
story.append(p('Hanoi, Vietnam | 0969717067 | thanhtunga2cvp@gmail.com', 'Contact'))
story.append(p('Summary', 'Section'))
story.append(p('Frontend Developer with 5 years of experience building banking and enterprise web applications, strongest in Angular, TypeScript, design systems, micro frontends and real-time user flows. Experienced in leading frontend foundations, reviewing code, working with design and product teams, and shipping customer-facing features for MB Bank business banking products. Currently strengthening React, testing and frontend system design for international frontend roles.'))
story.append(p('Core Skills', 'Section'))
story.append(p('<b>Frontend:</b> TypeScript, JavaScript, HTML, CSS, Angular, RxJS, NgRx, Angular CDK, Angular Material, React'))
story.append(p('<b>Architecture:</b> Nx workspace, micro frontends, SSR with Angular Universal, design systems, headless UI foundations'))
story.append(p('<b>Product engineering:</b> responsive UI, customer self-service, error reporting, customer rating, FAQ/manual features'))
story.append(p('<b>Integration and tooling:</b> RSocket, REST API integration, Postman, Google Analytics, Git, Nginx, Storybook'))
story.append(p('Experience', 'Section'))
story.append(p('MB Bank - Web Developer', 'Job'))
story.append(p('2022 - Present | Hanoi, Vietnam', 'Meta'))
mb_bullets = [
    'Led frontend development for BIZ 2.0 component library work, helping improve UI consistency across MB Bank applications through reusable foundations and design-system alignment.',
    'Built headless UI library foundations for MB Bank new website using Angular CDK, supporting more flexible and reusable frontend components.',
    'Worked directly with Prophet Design and internal stakeholders to clarify feature behavior, implementation constraints and product requirements.',
    'Established project codebase structure and reviewed code from participating developers to improve maintainability and consistency.',
    'Developed major features for MB Bank business banking website, including error reporting, customer rating, customer self-service, video manual, QR login via RSocket, user manual and FAQ modules.',
    'Built a customer support web application for BIZ MB Bank with RSocket-based chat between customers and IT support.',
    'Developed an SSR landing page using Angular Universal and built back-office modules for error, rating and menu management.'
]
story.append(ListFlowable([ListItem(p(b, 'CvBullet'), bulletColor=colors.HexColor('#111827')) for b in mb_bullets], bulletType='bullet', start='circle', leftIndent=11, bulletFontName=base_font, bulletFontSize=5, bulletOffsetY=2))
story.append(p('FPT Software - Frontend Web Developer', 'Job'))
story.append(p('2020 - 2021', 'Meta'))
fpt_bullets = [
    'Developed frontend features for E-Smart Invoice, an invoice creation web application built with React.',
    'Collaborated with project team members to deliver business-facing UI features and integrate frontend screens with backend services.'
]
story.append(ListFlowable([ListItem(p(b, 'CvBullet'), bulletColor=colors.HexColor('#111827')) for b in fpt_bullets], bulletType='bullet', start='circle', leftIndent=11, bulletFontName=base_font, bulletFontSize=5, bulletOffsetY=2))
story.append(p('MSO Lab - Student Researcher', 'Job'))
story.append(p('2021 - 2022', 'Meta'))
story.append(ListFlowable([ListItem(p('Researched a charging scheme to reduce node failure caused by energy depletion in Wireless Sensor Networks, practicing algorithmic thinking, simulation-oriented problem solving and technical writing.', 'CvBullet'), bulletColor=colors.HexColor('#111827'))], bulletType='bullet', start='circle', leftIndent=11, bulletFontName=base_font, bulletFontSize=5, bulletOffsetY=2))
story.append(p('Education', 'Section'))
story.append(p('<b>Hanoi University of Science and Technology</b> | 2018 - 2022 | Information and Communication Technologies | CPA: 3.32 / 4.00'))
story.append(p('Honors', 'Section'))
story.append(p('MB Outstanding Employee of Information and Technology Division, 2022'))
story.append(p('Targeted Improvement Areas', 'Section'))
story.append(p('Build stronger public React proof with tests; add practical evidence for testing, SQL/Linux and CI/CD; practice algorithm and frontend system design interviews in English.'))

doc = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=15*mm, leftMargin=15*mm, topMargin=13*mm, bottomMargin=13*mm)
doc.build(story)
print(out)
