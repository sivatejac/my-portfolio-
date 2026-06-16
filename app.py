from flask import Flask, render_template

app = Flask(__name__)

# Your personal info
personal_info = {
    "name": "Mike",
    "title": "Senior Python Full Stack Developer",
    "experience_years": "10+",
    "email": "Mike@email.com",
    "phone": "(012)-345-6789",
    "linkedin": "https://linkedin.com",
    "summary": """Results-driven Senior Python Developer with 10+ years of experience 
    building scalable backend systems, RESTful APIs, and data-driven applications. 
    Skilled in FastAPI, Django, Flask, cloud platforms (AWS, Azure, GCP), and 
    AI-powered solutions using LangChain and RAG architectures."""
}

# Your skills as a list of dictionaries
skills = [
    {"category": "Backend", "tools": "Python, FastAPI, Django, Flask, REST APIs, Microservices"},
    {"category": "Frontend", "tools": "React.js, HTML5, CSS3, JavaScript, Redux"},
    {"category": "Databases", "tools": "PostgreSQL, MySQL, MongoDB, Oracle, SQL Server"},
    {"category": "Cloud", "tools": "AWS, Microsoft Azure, Google Cloud (GCP), GKE, Vertex AI"},
    {"category": "DevOps", "tools": "Docker, Kubernetes, Jenkins, GitLab CI/CD, Terraform"},
    {"category": "AI & LLMs", "tools": "LangChain, LangGraph, RAG, OpenAI APIs, Prompt Engineering"},
    {"category": "Testing", "tools": "PyTest, Selenium WebDriver, Behave (BDD), Integration Testing"},
    {"category": "Data Engineering", "tools": "PySpark, Databricks, ETL Pipelines, Pandas, NumPy"},
    {"category": "Monitoring", "tools": "ELK Stack, Prometheus, Grafana, CloudWatch, Azure Monitor"},
]

# Your experience as a list of dictionaries
experience = [
    {
        "role": "Python Full Stack Developer",
        "company": "AT&T",
        "duration": "Aug 2024 – Present",
        "location": "Remote",
        "description": """Built scalable Python backend services using FastAPI and Django 
        for banking use cases. Developed REST APIs, data pipelines, and LLM-powered 
        AI agents using LangChain and LangGraph. Deployed containerized applications 
        on GKE and implemented CI/CD pipelines using GitHub Actions and Docker."""
    },
    {
        "role": "Python Full Stack Developer",
        "company": "Amazon",
        "duration": "Apr 2017 – Oct 2023",
        "location": "India",
        "description": """Developed full stack applications using FastAPI, Django, and 
        React. Built RESTful APIs, optimized PostgreSQL and MongoDB databases, and 
        deployed microservices on Azure cloud. Automated business workflows reducing 
        manual effort by 35%."""
    },
    {
        "role": "Python Developer",
        "company": "Info Edge Solutions",
        "duration": "May 2015 – Apr 2017",
        "location": "India",
        "description": """Developed Python-based backend services and automation tools 
        for supply chain workflows. Built RESTful APIs, designed SQL data pipelines, 
        and integrated systems with AWS services including S3, Lambda, and CloudWatch."""
    },
]

# Your education
education = [
    {
        "degree": "Master's in Information Technology & Management",
        "institution": "University of Florida",
        "year": "2025"
    },
    {
        "degree": "Bachelor's in Information Technology",
        "institution": "JNTUH",
        "year": "2025"
    },
    {
        "degree": "CompTIA+ Certification",
        "institution": "System Administration, Networking & Cloud Security",
        "year": ""
    },
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        personal_info=personal_info,
        skills=skills,
        experience=experience,
        education=education
    )

if __name__ == "__main__":
    app.run(debug=True)