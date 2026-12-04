import os
import sys
import subprocess


# Ensure ReportLab is installed
try:
    import reportlab  # noqa: F401
except ImportError:
    print("Installing reportlab...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "reportlab"])


from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable,
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors


def create_resume():
    output_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.join(output_dir, "Onkar_Purjalkar_Resume.pdf")

    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = getSampleStyleSheet()
    story = []

    # Color palette
    primary_color = colors.HexColor("#0f172a")
    secondary_color = colors.HexColor("#4f46e5")
    text_dark = colors.HexColor("#334155")
    accent_color = colors.HexColor("#0d9488")

    # Typography styles
    name_style = ParagraphStyle(
        "NameStyle",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=4,
    )

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=16,
        textColor=secondary_color,
        spaceAfter=8,
    )

    contact_style = ParagraphStyle(
        "ContactStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        textColor=text_dark,
    )

    section_heading = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        leading=17,
        textColor=primary_color,
        spaceBefore=12,
        spaceAfter=4,
    )

    bold_body = ParagraphStyle(
        "BoldBody",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=9.5,
        leading=13,
        textColor=primary_color,
    )

    body_style = ParagraphStyle(
        "BodyStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=13,
        textColor=text_dark,
        spaceAfter=4,
    )

    bullet_style = ParagraphStyle(
        "BulletStyle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=text_dark,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=3,
    )

    right_bold_style = ParagraphStyle(
        "RightTextBold",
        parent=bold_body,
        alignment=2,
    )

    right_body_style = ParagraphStyle(
        "RightText",
        parent=body_style,
        alignment=2,
    )

    accent_right_style = ParagraphStyle(
        "RightTextAccent",
        parent=body_style,
        fontName="Helvetica-Bold",
        textColor=accent_color,
        alignment=2,
    )

    def add_section_heading(title):
        story.append(Paragraph(title, section_heading))
        story.append(
            HRFlowable(
                width="100%",
                thickness=0.5,
                color=colors.lightgrey,
                spaceAfter=8,
            )
        )

    def add_experience(company, role, duration, bullets):
        header = [[
            Paragraph(f"<b>{company}</b> — {role}", bold_body),
            Paragraph(f"<b>{duration}</b>", right_bold_style),
        ]]

        table = Table(header, colWidths=[380, 150])
        table.setStyle(
            TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
            ])
        )

        story.append(table)
        story.append(Spacer(1, 4))

        for bullet in bullets:
            story.append(Paragraph(f"&#8226; {bullet}", bullet_style))

        story.append(Spacer(1, 8))

    # 1. Header
    story.append(Paragraph("ONKAR PURJALKAR", name_style))
    story.append(
        Paragraph(
            "Machine Learning Engineer &amp; Software Developer",
            title_style,
        )
    )

    contact_text = (
        "<b>Email:</b> onkarpurjalkar90.40@gmail.com | "
        "<b>LinkedIn:</b> linkedin.com/in/onkar-purjalkar-b63b74391 | "
        "<b>GitHub:</b> github.com/Onkar-p | "
       " <b>Portfolio:</b> https://onkar-purjalkar.vercel.app/ | "
        "<b>Mobile:</b> +91 9421785743 | "
        "<b>Location:</b> India"
    )
    story.append(Paragraph(contact_text, contact_style))
    story.append(Spacer(1, 10))
    story.append(
        HRFlowable(
            width="100%",
            thickness=2,
            color=secondary_color,
            spaceAfter=15,
        )
    )

    # 2. Professional Summary
    add_section_heading("PROFESSIONAL SUMMARY")
    summary_text = (
        "B.Tech student and aspiring Machine Learning Engineer with "
        "experience developing Python applications, machine learning "
        "projects, and interactive web interfaces. Familiar with data "
        "analysis, model development, software testing, and application "
        "development. Completed internships in Data Science and Software "
        "Quality Assurance, gaining exposure to professional workflows "
        "and software development practices."
    )
    story.append(Paragraph(summary_text, body_style))
    story.append(Spacer(1, 8))

    # 3. Education
    add_section_heading("EDUCATION")

    education_data = [
        [
            Paragraph(
                "<b>Bachelor of Technology (B.Tech) — MGM's College of "
                "Engineering, Nanded</b><br/>"
                "Major in Information Technology; Minor in Artificial "
                "Intelligence and Machine Learning",
                body_style,
            ),
            Paragraph(
                "<font color='#4f46e5'><b>Expected: 2028</b></font>",
                right_body_style,
            ),
        ],
        [
            Paragraph(
                "<b>Diploma in Information Technology</b><br/>"
                "Government Polytechnic, Nanded",
                body_style,
            ),
            Paragraph(
                "<font color='#4f46e5'><b>Completed: 2025</b></font>",
                right_body_style,
            ),
        ],
    ]

    education_table = Table(education_data, colWidths=[380, 150])
    education_table.setStyle(
        TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
        ])
    )
    story.append(education_table)
    story.append(Spacer(1, 8))

    # 4. Work Experience
    add_section_heading("WORK EXPERIENCE")

    add_experience(
        "LogicVeda Technologies",
        "Data Science & Analytics Intern",
        "5th Dec2026 - Present",
        [
            "Currently gaining practical experience in Data Science and Data Analytics.",
            "Working with data analysis and machine learning workflows.",
            "Building practical knowledge of data preprocessing, model development, and analytical techniques.",
        ],
    )

    add_experience(
        "Fourise Software Solutions Pvt. Ltd.",
        "Data Science Intern",
        "3 Months",
        [
            "Completed a Data Science internship program from "
            "2 July 2026 to 14 September 2026.",
            "Gained practical exposure to organizational departments, "
            "business operations, workflows, and development processes.",
            "Developed an understanding of management practices and "
            "organizational processes while demonstrating dedication, "
            "diligence, and willingness to learn.",
        ],
    )

    add_experience(
        "JOBITO",
        "Software Quality Assurance (SQA) Intern",
        "2 Months",
        [
            "Executed manual testing and developed test plans to check "
            "the functionality, reliability, and security of web applications.",
            "Collaborated with developer teams to document, track, and "
            "verify the resolution of bugs in a database-driven system.",
            "Gained practical knowledge of the Software Development "
            "Life Cycle (SDLC) and software quality assurance practices.",
        ],
    )

    # 5. Projects
    add_section_heading("PROJECTS")

    def add_project(title, technologies, bullets):
        project_header = [[
            Paragraph(f"<b>{title}</b>", bold_body),
            Paragraph(technologies, accent_right_style),
        ]]

        project_table = Table(project_header, colWidths=[350, 180])
        project_table.setStyle(
            TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
            ])
        )

        story.append(project_table)
        story.append(Spacer(1, 3))

        for bullet in bullets:
            story.append(Paragraph(f"&#8226; {bullet}", bullet_style))

        story.append(Spacer(1, 7))

    add_project(
        "MindCare.ai — Mental Health Score Predictor",
        "<b>Python, Pandas, NumPy, Scikit-learn, Flask</b>",
        [
            "Developed a machine learning application that estimates a mental health score (0–10) using inputs such as sleep, stress, study habits, and screen time.",
            "Prepared and processed input data using Pandas and NumPy, and developed a predictive model with Scikit-learn.",
            "Built an application interface to present prediction results along with practical precautions and suggestions.",
        ],
    )

    add_project(
        "KrushiSarathi — AI-Based Agriculture Assistance System",
        "<b>Python, Machine Learning, Flask, Scikit-learn</b>",
        [
            "Developed an agriculture-focused system combining plant disease identification and crop-yield prediction features.",
            "Prepared agricultural and image data for machine learning workflows and integrated trained models into the application.",
            "Designed the project to help users access crop-related predictions and decision-support information.",
        ],
    )

    

    add_project(
        "Air Quality Monitoring &amp; Predictor",
        "<b>Random Forest, Streamlit, Pandas</b>",
        [
            "Built a machine learning system using Random Forest "
            "Regression to predict Air Quality Index (AQI) values.",
            "Developed an interactive Streamlit interface to display "
            "pollution metrics, trends, and warning messages.",
            "Preprocessed environmental datasets using NumPy and Pandas "
            "for model training.",
        ],
    )

   

    # 6. Technical Skills
    add_section_heading("TECHNICAL SKILLS")

    skills_data = [
        [
            Paragraph("<b>Programming &amp; Web:</b>", bold_body),
            Paragraph("Python, PHP, JavaScript, SQL, HTML5, CSS3", body_style),
        ],
        [
            Paragraph("<b>Machine Learning &amp; Data:</b>", bold_body),
            Paragraph(
                "Scikit-learn, Random Forest, NumPy, Pandas, Deep learning , NLP",
                body_style,
            ),
        ],
        [
            Paragraph("<b>Frameworks &amp; Databases:</b>", bold_body),
            Paragraph("Streamlit, Flask, MySQL, SQLite", body_style),
        ],
        [
            Paragraph("<b>Tools &amp; Concepts:</b>", bold_body),
            Paragraph(
                "Git, GitHub, API Integration, Software Testing, "
                "CI/CD",
                body_style,
            ),
        ],
    ]

    skills_table = Table(skills_data, colWidths=[160, 370])
    skills_table.setStyle(
        TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 0),
            ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 0),
        ])
    )
    story.append(skills_table)
    story.append(Spacer(1, 8))

    # 7. Certifications
    add_section_heading("CERTIFICATIONS")
    story.append(
        Paragraph(
            "&#8226; Machine Learning with Python — <b>IBM</b>",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "&#8226; Python, NumPy and Pandas — <b>Infosys Springboard</b>",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "&#8226; The Complete Full Stack Web Development Bootcamp — "
            "<b>Udemy</b>",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "&#8226; PHP and MySQL — <b>Spoken Tutorial, IIT Bombay</b>",
            bullet_style,
        )
    )

    # Build PDF
    doc.build(story)
    print(f"Resume generated successfully: {pdf_path}")


if __name__ == "__main__":
    create_resume()
