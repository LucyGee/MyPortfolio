from django.shortcuts import render

# Create your views here.
def home(request):
    context = {
        "name": "Lucy Githinji",
        "title": "Software Engineer",
        "professional_summary":("I am a results-driven Software Engineer with experience in full-stack development, quality assurance and software support. "
                                "I strive to work well with cross-functional teams and ensuring adherence to coding, security, and quality standards. " 
                                "I am passionate about using technology to solve real-world problems and improve system performance and user experience."),
        "linked_in":"https://www.linkedin.com/in/lucy-githinji-033083198/",
        "whatsapp":"https://wa.me/254706245760",
        "location":"Nairobi,Kenya",
        "email":"lucienduta9148@gmail.com",
        "phone_no":"+254706245760",
        "years_of_experience":"4",
        "my_motto":"Code. Create. Conquer.",
        "primary_skills": [
            {"name":"HTML","icon":"bi bi-file-earmark-code"},
            {"name":"CSS/Bootstrap","icon":"bi bi-paint-bucket"},
            {"name":"JavaScript","icon":"bi bi-filetype-js"},
            {"name":"Java","icon":"bi bi-cpu"},
            {"name":"C++","icon":"bi bi-code-slash"},
            {"name":"Oracle SQL","icon":"bi bi-database"},
            {"name":"Git","icon":"bi bi-git"},
            {"name":"Python","icon":"bi bi-terminal"}
        ],
        "category_skills":[
            {
                "title":"Technical Expertise",
                "subtitle":"",
                "sub_skill":[
                    {"name":"Software Development","percentage":"90"},
                    {"name":"Database Management","percentage":"87"},
                    {"name":"Quality Assuarance","percentage":"90"},
                    {"name":"Version Control","percentage":"85"},
                    {"name":"Reporting and Analytic Tools","percentage":"75"}
                ]
            },
            {
                "title":"Project Management",
                "subtitle":"",
                "sub_skill":[
                    {"name":"Leaadership and collaboration","percentage":"80"},
                    {"name":"Project Management","percentage":"95"},
                    {"name":"Strategic and Analytical Thinking","percentage":"90"}
                ]
            }
        ],
        "service_title":"I am passionate about delivering complete software solutions that not only function beautifully but also perform reliably in real-world environments.",
        "service_subtitle":"By focusing on thoughtful design, quality, and continuous improvement, I help organizations build systems that enhance productivity, support users, and drive sustainable growth.",
        "services": [
            {
                "service_icon": "bi bi-code-square",
                "service_name": "Full Stack Development",
                "service_desc": "Design and build responsive, scalable web and desktop applications that deliver seamless user experiences and reliable performance."
            },
            {
                "service_icon": "bi bi-check-circle",
                "service_name": "Quality Assuarance",
                "service_desc": "Ensure software reliability and performance through thorough testing, defect prevention and quality improvement practices."
            },
            {
                "service_icon": "bi bi-life-preserver",
                "service_name": "Software Support",
                "service_desc": "Proactive troubleshooting and technical support to maintain system stability, resolve issues and enhance user satisfaction."
            },
            
        ],
        "quote":"Turning ideas into reliable digital solutions.",
        "work_experience": [
            {
                "title": "Software Engineer",
                "company": "Indra Ltd",
                "period": "Aug 2022 to Present",
                "tasks": ["Maintenance and enhancement of existing software applications.",
                         "Debugging, troubleshooting, and resolving software defects and technical issues.",
                         "Designing, developing, and testing new features based on business and user requirements." ,
                         "Writing clean, efficient, and maintainable code in line with best practices and coding standards.", 
                         "Collaborating with cross-functional teams: designers, QA, and project managers to deliver solutions on time.",
                         "Identified, documented, and tracked software defects."],
                "skills":["C++", "Java", "Oracle SQL", "PowerBuilder", "SVN", "Pentaho Reporting"],
            },
            {
                "title": "Software Developer",
                "company": "MSpace Solutions Ltd",
                "period": "Jan 2022-Jul 2022",
                "tasks": ["Designed and implemented dynamic user interfaces using Java PrimeFaces, HTML, CSS, and JavaScript.",
                          "Developed robust backend services with Java, ensuring scalability, security, and high performance. ",
                          "Designed, created, and optimized MySQL databases: schema design, stored procedures, query optimization.",
                            "Conducted debugging, troubleshooting, and performance tuning to resolve issues across the full stack.",
                            "Performed unit testing and integration testing to validate functionality and system stability."],
                "skills":["Java", "Primefaces", "CSS", "JavaScript", "MySQL", "Gitlab", "Node js"]            
            },
            {
                "title": "Student Intern",
                "company": "IIpay Africa",
                "period": "Jul 2019-Sep 2019",
                "tasks": ["Ticketing website project under SlashDotLabs.",
                          "The project was a PHP web application using the CodeIgniter framework for online event ticket purchases.",
                            "Built and styled responsive front-end interfaces with HTML and CSS to enhance user experience.",
                            "Collaborated with team members to integrate front-end and back-end components."],
                "skills":["HTML", "CSS", "JavaScript", "PHP", "MySQL"]
            }
        ],
        "education":[
            {
                "icon":"bi bi-laptop",
                "course_info":"Bachelor of Science in Computer Science",
                "school":"Egerton University",
                "period": "Aug 2016-Dec 2020",
                "honours":"Second Class Honours-Upper Division",
                "details":("Covered programming, algorithms, data structures, databases, and software development methodologies. "
                           "I gained hands-on experience in building applications, problem-solving, and understanding how technology drives innovation.")
            },
            {
                "icon":"bi bi-mortarboard",
                "course_info":"High School",
                "school":"Alliance Girls High School",
                "period": "Jan 2012-Dec 2015",
                "honours":"A-",
                "details":("Completed high school in Kenya with emphasis on STEM subjects, building a solid foundation for further studies in Computer Science.")
            }
        ]
    }

    return render(request, "index.html", context)


