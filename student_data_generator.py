import json
import random
from datetime import datetime, timedelta
from typing import List, Dict

# Sample data pools
FIRST_NAMES = [
    "Emma", "Liam", "Olivia", "Noah", "Ava", "Ethan", "Sophia", "Mason", "Isabella", "William",
    "Mia", "James", "Charlotte", "Benjamin", "Amelia", "Lucas", "Harper", "Alexander", "Evelyn", "Michael",
    "Abigail", "Daniel", "Emily", "Matthew", "Elizabeth", "Jackson", "Sofia", "Sebastian", "Avery", "David",
    "Ella", "Joseph", "Madison", "Samuel", "Scarlett", "Henry", "Victoria", "Owen", "Aria", "Wyatt",
    "Grace", "John", "Chloe", "Jack", "Camila", "Luke", "Penelope", "Jayden", "Riley", "Ryan"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
    "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
    "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson",
    "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts"
]

COLLEGES = [
    "Stanford University", "MIT", "Harvard University", "UC Berkeley", "Carnegie Mellon University",
    "Georgia Tech", "University of Washington", "University of Illinois Urbana-Champaign", 
    "University of Texas at Austin", "Caltech", "Princeton University", "Yale University",
    "Cornell University", "Columbia University", "University of Michigan", "UCLA", "UC San Diego",
    "Northwestern University", "University of Pennsylvania", "Duke University", "Rice University",
    "Vanderbilt University", "Emory University", "University of Southern California", "NYU",
    "Boston University", "University of Florida", "Ohio State University", "Penn State University",
    "University of Wisconsin-Madison", "University of Minnesota", "Purdue University", "Virginia Tech"
]

MAJORS = [
    "Computer Science", "Software Engineering", "Data Science", "Information Systems", 
    "Electrical Engineering", "Mechanical Engineering", "Biomedical Engineering", "Chemical Engineering",
    "Mathematics", "Statistics", "Physics", "Biology", "Chemistry", "Business Administration",
    "Economics", "Finance", "Marketing", "Psychology", "Political Science", "International Relations",
    "English Literature", "Communications", "Graphic Design", "Industrial Design", "Architecture"
]

PROGRAMMING_LANGUAGES = [
    "Python", "JavaScript", "Java", "C++", "C#", "Go", "Rust", "TypeScript", "Swift", "Kotlin",
    "PHP", "Ruby", "Scala", "R", "MATLAB", "SQL", "HTML/CSS", "Dart", "C", "Perl"
]

FRAMEWORKS_TOOLS = [
    "React", "Angular", "Vue.js", "Node.js", "Express.js", "Django", "Flask", "Spring Boot",
    "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "Docker", "Kubernetes", "AWS",
    "Azure", "Google Cloud", "Git", "Jenkins", "MongoDB", "PostgreSQL", "MySQL", "Redis",
    "Elasticsearch", "Apache Kafka", "Apache Spark", "Tableau", "Power BI", "Figma", "Adobe Creative Suite"
]

CAREER_INTERESTS = [
    "Software Development", "Data Science", "Machine Learning", "Artificial Intelligence",
    "Web Development", "Mobile App Development", "Cloud Computing", "DevOps", "Cybersecurity",
    "Product Management", "UX/UI Design", "System Architecture", "Database Administration",
    "Business Intelligence", "Research and Development", "Consulting", "Entrepreneurship",
    "Financial Technology", "Healthcare Technology", "EdTech", "Gaming", "Robotics",
    "Blockchain", "IoT Development", "AR/VR Development", "Digital Marketing", "E-commerce"
]

INDUSTRIES = [
    "Technology", "Finance", "Healthcare", "Education", "E-commerce", "Gaming", "Media",
    "Transportation", "Energy", "Manufacturing", "Consulting", "Government", "Non-profit",
    "Startups", "Big Tech", "Fintech", "Biotech", "Automotive", "Aerospace", "Entertainment"
]

PROJECT_TYPES = [
    "Web Application", "Mobile App", "Data Analysis Project", "Machine Learning Model",
    "AI Chatbot", "E-commerce Platform", "Social Media App", "Game Development",
    "IoT Device", "Blockchain Application", "API Development", "Database Design",
    "Cybersecurity Tool", "Data Visualization Dashboard", "Recommendation System",
    "Computer Vision Project", "Natural Language Processing", "Trading Algorithm"
]

def generate_skills(num_skills: int = None) -> List[str]:
    """Generate a random set of programming languages and tools"""
    if num_skills is None:
        num_skills = random.randint(3, 8)
    
    # Ensure at least one programming language
    skills = [random.choice(PROGRAMMING_LANGUAGES)]
    
    # Add more programming languages
    remaining_langs = [lang for lang in PROGRAMMING_LANGUAGES if lang not in skills]
    skills.extend(random.sample(remaining_langs, min(random.randint(1, 3), len(remaining_langs))))
    
    # Add frameworks and tools
    remaining_slots = num_skills - len(skills)
    if remaining_slots > 0:
        skills.extend(random.sample(FRAMEWORKS_TOOLS, min(remaining_slots, len(FRAMEWORKS_TOOLS))))
    
    return skills[:num_skills]

def generate_projects(num_projects: int = None) -> List[Dict]:
    """Generate project descriptions"""
    if num_projects is None:
        num_projects = random.randint(2, 5)
    
    projects = []
    for _ in range(num_projects):
        project_type = random.choice(PROJECT_TYPES)
        technologies = random.sample(PROGRAMMING_LANGUAGES + FRAMEWORKS_TOOLS, random.randint(2, 4))
        
        project = {
            "title": f"{project_type} - {random.choice(['Personal', 'Team', 'Academic', 'Hackathon'])} Project",
            "description": f"Developed a {project_type.lower()} using {', '.join(technologies)}. "
                          f"Implemented key features and gained experience in {random.choice(technologies)}.",
            "technologies": technologies,
            "duration": f"{random.randint(1, 6)} months"
        }
        projects.append(project)
    
    return projects

def generate_courses(major: str) -> List[str]:
    """Generate relevant courses based on major"""
    base_courses = ["Data Structures", "Algorithms", "Database Systems", "Software Engineering"]
    
    major_specific = {
        "Computer Science": ["Operating Systems", "Computer Networks", "Compiler Design", "AI/ML"],
        "Data Science": ["Statistics", "Machine Learning", "Data Mining", "Big Data Analytics"],
        "Electrical Engineering": ["Digital Systems", "Signal Processing", "Embedded Systems"],
        "Business Administration": ["Strategic Management", "Marketing", "Finance", "Operations"],
        "Mathematics": ["Linear Algebra", "Calculus", "Discrete Math", "Statistics"]
    }
    
    courses = base_courses.copy()
    if major in major_specific:
        courses.extend(major_specific[major])
    else:
        courses.extend(random.sample(sum(major_specific.values(), []), 3))
    
    return random.sample(courses, min(len(courses), random.randint(4, 7)))

def generate_resume_text(student: Dict) -> str:
    """Generate a comprehensive resume-like text description"""
    resume = f"""
{student['name']} is a {student['age']}-year-old {student['major']} student at {student['college']} 
with a {student['gpa']:.1f} GPA, graduating in {student['graduation_year']}.

Technical Skills: Proficient in {', '.join(student['skills'][:3])} and experienced with 
{', '.join(student['skills'][3:6]) if len(student['skills']) > 3 else 'various technologies'}.

Academic Background: Completed coursework in {', '.join(student['courses'][:4])} with strong 
performance in technical subjects.

Project Experience: 
"""
    
    for i, project in enumerate(student['projects'][:2]):
        resume += f"• {project['title']}: {project['description']}\n"
    
    resume += f"""
Career Interests: Passionate about {', '.join(student['career_interests'][:3])} with particular 
interest in {random.choice(student['industries'])} industry.

Leadership & Activities: Active in student organizations and technical communities, with experience 
in collaborative projects and team leadership.
"""
    
    return resume.strip()

def generate_student() -> Dict:
    """Generate a single synthetic student profile"""
    name = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
    major = random.choice(MAJORS)
    college = random.choice(COLLEGES)
    age = random.randint(19, 25)
    graduation_year = datetime.now().year + random.randint(0, 3)
    gpa = round(random.uniform(2.5, 4.0), 2)
    
    # Generate related skills and interests based on major
    skills = generate_skills()
    career_interests = random.sample(CAREER_INTERESTS, random.randint(2, 5))
    industries = random.sample(INDUSTRIES, random.randint(2, 4))
    projects = generate_projects()
    courses = generate_courses(major)
    
    student = {
        "id": random.randint(1000, 9999),
        "name": name,
        "age": age,
        "college": college,
        "major": major,
        "gpa": gpa,
        "graduation_year": graduation_year,
        "skills": skills,
        "career_interests": career_interests,
        "industries": industries,
        "projects": projects,
        "courses": courses,
        "email": f"{name.lower().replace(' ', '.')}@{college.lower().replace(' ', '').replace('university', 'edu')}",
    }
    
    # Generate comprehensive resume text
    student["resume"] = generate_resume_text(student)
    
    return student

def generate_student_dataset(num_students: int = 200) -> List[Dict]:
    """Generate a complete dataset of synthetic students"""
    print(f"Generating {num_students} synthetic student profiles...")
    
    students = []
    for i in range(num_students):
        if (i + 1) % 50 == 0:
            print(f"Generated {i + 1}/{num_students} students...")
        
        student = generate_student()
        students.append(student)
    
    print(f"✅ Successfully generated {len(students)} student profiles!")
    return students

def save_dataset(students: List[Dict], filename: str = "students_dataset.json"):
    """Save the dataset to a JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(students, f, indent=2, ensure_ascii=False)
    print(f"💾 Dataset saved to {filename}")

def preview_dataset(students: List[Dict], num_preview: int = 3):
    """Preview a few student profiles"""
    print(f"\n📋 Preview of {num_preview} student profiles:")
    print("=" * 80)
    
    for i, student in enumerate(students[:num_preview]):
        print(f"\n👤 Student {i+1}:")
        print(f"Name: {student['name']}")
        print(f"College: {student['college']}")
        print(f"Major: {student['major']} (GPA: {student['gpa']})")
        print(f"Skills: {', '.join(student['skills'][:5])}")
        print(f"Career Interests: {', '.join(student['career_interests'][:3])}")
        print(f"Resume Preview: {student['resume'][:200]}...")
        print("-" * 80)

if __name__ == "__main__":
    # Generate the dataset
    students = generate_student_dataset(200)
    
    # Preview some students
    preview_dataset(students)
    
    # Save to file
    save_dataset(students, "students_dataset.json")
    
    print(f"\n🎉 Dataset generation complete!")
    print(f"📊 Generated {len(students)} diverse student profiles")
    print(f"🔍 Each profile includes: personal info, education, skills, projects, and resume text")
