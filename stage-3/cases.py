cases = [
    {
        "post": "React dev, Lumio, Bangalore. 3 yrs exp. 8-12 LPA",
        "expected": {
            "is_job_post": True,
            "cities": ["Bangalore"],
            "remote": False,
            "min_years": 3,
            "salary_min_lakh_per_year": 8,
            "salary_max_lakh_per_year": 12,
        },
    },
    {
        "post": """
        Just sharing an update:
        Lumora Technologies has successfully completed 5 years in Bangalore!
        We currently have 3 development teams working on React, Python and AI.
        Our engineers have salaries ranging between 8-15 LPA.
        Looking forward to expanding our engineering capabilities next year.
        Happy anniversary to the entire team!
        """,
        "expected": {
            "is_job_post": False,
            "cities": [],
            "remote": False,
            "min_years": None,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        Hiring Alert

        Company: Nexora Digital
        Position: Backend Developer (Python / FastAPI)
        Locations: Bangalore OR Hyderabad (candidate can choose either)
        Experience: 2-4 years
        CTC: 10-16 LPA depending on interview performance.

        Must have experience with PostgreSQL, Redis and REST APIs.
        Immediate joiners preferred. Please share your updated CV.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Bangalore", "Hyderabad"],
            "remote": False,
            "min_years": 2,
            "salary_min_lakh_per_year": 10,
            "salary_max_lakh_per_year": 16,
        },
    },
    {
        "post": """
        We're expanding at CloudVanta!

        Role: Full Stack Engineer
        Stack: Next.js, TypeScript, Node.js, PostgreSQL
        Experience: 3+ years building production applications.

        Location: Fully remote. Work from anywhere in India.
        No office attendance required. Candidates from any Indian city
        are welcome.

        Compensation: 15-22 LPA.
        Good communication and ownership skills are important.
        Apply through careers@cloudvanta.example
        """,
        "expected": {
            "is_job_post": True,
            "cities": [],
            "remote": True,
            "min_years": 3,
            "salary_min_lakh_per_year": 15,
            "salary_max_lakh_per_year": 22,
        },
    },
    {
        "post": """
        Hiring: Junior Software Developer | ByteForge Labs

        Location: Pune
        Eligibility:
        - 2025/2026 graduates
        - Freshers welcome (0 years experience)
        - Candidates with up to 1 year of internship or professional
          experience can also apply.

        Skills: Java, Spring Boot, SQL and basic DSA.
        Salary: 4.5-6 LPA.
        Internship experience is an advantage but not mandatory.

        Please mention your graduation year in the application.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Pune"],
            "remote": False,
            "min_years": 0,
            "salary_min_lakh_per_year": 4.5,
            "salary_max_lakh_per_year": 6,
        },
    },
    {
        "post": """
        Hiring Now | PixelNest Systems

        We are looking for a React.js Developer to join our frontend team
        in Chennai.

        Requirements:
        - Strong JavaScript and TypeScript fundamentals
        - React hooks and state management
        - REST API integration
        - Familiarity with Git and frontend testing.

        Compensation: 9-14 LPA based on technical assessment.
        Hybrid working model, 3 days from office.

        Interested candidates can DM their portfolio and resume.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Chennai"],
            "remote": False,
            "min_years": None,
            "salary_min_lakh_per_year": 9,
            "salary_max_lakh_per_year": 14,
        },
    },
    {
        "post": """
        Opening at DevOrbit Technologies

        Position: Software Engineer - Backend
        Location: Gurgaon (office-based)
        Experience: Minimum 4 years.

        Tech stack:
        Python, Django, Celery, PostgreSQL, Docker and AWS.

        We need someone who has handled production workloads and
        understands database optimisation and API performance.

        Immediate joiners preferred, although candidates with a
        30-day notice period can also apply.

        Share your profile with hiring@devorbit.example.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Gurgaon"],
            "remote": False,
            "min_years": 4,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        Need a Python Developer ASAP!

        Company: QuantaLoop Innovations
        Location: Bangalore / Bengaluru
        Experience: 2+ years in Python, Flask or FastAPI.

        Budget is around 60k per month (fixed monthly salary).
        Depending on the candidate, we can stretch to 75,000 monthly.

        This is a full-time, work-from-office position.
        Knowledge of PostgreSQL and cloud deployment is mandatory.

        Only candidates who can join within 15 days should apply.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Bangalore"],
            "remote": False,
            "min_years": 2,
            "salary_min_lakh_per_year": 7.2,
            "salary_max_lakh_per_year": 9,
        },
    },
    {
        "post": """
        Hi everyone! Looking for new opportunities. Please help with
        referrals if possible.

        I'm a React and Node.js developer with 2.5 years of experience.
        Currently based in Bangalore but open to relocating to Pune
        or Hyderabad.

        Skills: React, Next.js, JavaScript, Express, MongoDB and AWS.
        My current CTC is 6 LPA and expected CTC is around 9-10 LPA.

        Notice period: 30 days.
        Available for immediate interviews.

        Please DM me if you know of any suitable openings.
        Thanks in advance!
        """,
        "expected": {
            "is_job_post": False,
            "cities": [],
            "remote": False,
            "min_years": None,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        URGENT HIRING - PLEASE SHARE IN YOUR NETWORK

        Hi all,

        One of our client companies, VeyraStack Technologies, is
        looking for multiple developers. This is NOT an internship.

        1) Frontend Developer - React / Next.js
        2) Backend Developer - Python / FastAPI
        3) Full Stack Developer - MERN

        Exp: 2 to 5 years (depending on position).
        Candidates with minimum 2 yrs of relevant hands-on experience
        are preferred. Strong project experience is a must.

        Location: Bangalore OR Chennai.
        Bangalore candidates will work from office.
        Chennai team has a hybrid arrangement (2 days office).

        Some flexibility for exceptional candidates, but this is NOT
        a completely remote opportunity.

        Salary: 8-18 LPA depending on role and interview.
        Frontend: 8-12 LPA
        Backend: 10-15 LPA
        Full stack: 12-18 LPA

        Skills required:
        React, Next.js, Python, Node, SQL, MongoDB, Git, Docker.
        Notice period: Immediate to 30 days preferred.

        Please don't call directly.
        Send resume with:
        Name:
        Total experience:
        Relevant experience:
        Current location:
        Expected CTC:
        Notice period:

        Forwarded as received. Salary and role allocation subject to
        final discussion with the hiring team.

        Contact: hr@veyrastack.example

        Share with anyone who might be interested. Thanks!
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Bangalore", "Chennai"],
            "remote": False,
            "min_years": 2,
            "salary_min_lakh_per_year": 8,
            "salary_max_lakh_per_year": 18,
        },
    },
    {
        "post": "Hiring SDE-1 at Nimbuzo, Hyderabad / Remote. 0-2 yrs exp. CTC 6-10 LPA",
        "expected": {
            "is_job_post": True,
            "cities": ["Hyderabad"],
            "remote": True,
            "min_years": 0,
            "salary_min_lakh_per_year": 6,
            "salary_max_lakh_per_year": 10,
        },
    },
    {
        "post": """
        Backend Engineer, Tarqen Labs, Noida.
        Hybrid, 3 days in office.
        4+ yrs. Salary: best in industry
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Noida"],
            "remote": False,
            "min_years": 4,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        Intern at Pixelmoor, Pune.
        Stipend 25,000/month for 6 months.
        Freshers welcome
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Pune"],
            "remote": False,
            "min_years": 0,
            "salary_min_lakh_per_year": 3,
            "salary_max_lakh_per_year": 3,
        },
    },
    {
        "post": """
        We've closed the React Developer role at Ovantra
        (Chennai, 12 LPA).
        Thanks to everyone who applied!
        """,
        "expected": {
            "is_job_post": False,
            "cities": [],
            "remote": False,
            "min_years": None,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        Data Engineer, Quillstack.
        Mumbai or Gurugram.
        5+ yrs.
        Pay 1.2L to 1.5L per month
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Mumbai", "Gurugram"],
            "remote": False,
            "min_years": 5,
            "salary_min_lakh_per_year": 14.4,
            "salary_max_lakh_per_year": 18,
        },
    },
    {
        "post": """
        Frontend Developer

        Company: HackedIn Solutions
        Location: Bengaluru, Karnataka, India
        Working style: Hybrid
        Experience: 1–4 years
        Openings: 2

        Responsibilities:
        - Build production interfaces using React and TypeScript.
        - Own performance budgets and improve Core Web Vitals.
        - Implement accessible interfaces following WCAG 2.1 AA.
        - Maintain and extend shared component libraries.

        Requirements:
        - Strong React and modern JavaScript.
        - TypeScript experience in production.
        - CSS, responsive design and animation.
        - Understanding of browser rendering and accessibility.

        Salary: ₹6 LPA – ₹13 LPA per year.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Bengaluru"],
            "remote": False,
            "min_years": 1,
            "salary_min_lakh_per_year": 6,
            "salary_max_lakh_per_year": 13,
        },
    },
    {
        "post": """
        Software Engineer II – Full Stack Developer

        Company: Honeywell
        Location: Bangalore, Karnataka
        Working style: Hybrid
        Experience: 4+ years

        Tech stack:
        React.js, .NET Core, Microsoft Azure.

        Responsibilities:
        - Design and build cloud-native SaaS applications.
        - Develop full-stack features across UI, APIs and services.
        - Work with microservices architecture.
        - Handle deployment and application scalability.
        - Mentor junior engineers.

        Reports to: Senior Software Engineering Supervisor.
        """,
        "expected": {
            "is_job_post": True,
            "cities": ["Bangalore"],
            "remote": False,
            "min_years": 4,
            "salary_min_lakh_per_year": None,
            "salary_max_lakh_per_year": None,
        },
    },
    {
        "post": """
        Senior Backend Engineer (Go)

        Company: Estackly
        Location: Remote, India
        Employment: Full-time
        Experience: 4+ years
        Salary: ₹25–40 LPA
        Posted: 31 October 2026

        Responsibilities:
        - Design and build backend features for checkout and payments.
        - Integrate payment and courier providers.
        - Improve query performance and background jobs.
        - Maintain monitoring and platform reliability.
        - Review code and write tests.

        Requirements:
        - 4+ years building production web backends.
        - At least 2 years of Go experience.
        - Strong SQL and PostgreSQL knowledge.
        - Experience with payment or billing systems.
        - Comfortable working remotely.
        """,
        "expected": {
            "is_job_post": True,
            "cities": [],
            "remote": True,
            "min_years": 4,
            "salary_min_lakh_per_year": 25,
            "salary_max_lakh_per_year": 40,
        },
    },
]
