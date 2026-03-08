# skill_database.py

CAREER_SKILLS = {
    "Data Scientist": [
        "python", "machine learning", "statistics", "sql", "data visualization",
        "pandas", "numpy", "scikit-learn", "tensorflow", "deep learning",
        "r", "tableau", "power bi", "data wrangling", "feature engineering",
        "nlp", "matplotlib", "seaborn", "jupyter", "data analysis"
    ],
    "AI Engineer": [
        "python", "tensorflow", "pytorch", "deep learning", "neural networks",
        "nlp", "computer vision", "mlops", "docker", "kubernetes",
        "model deployment", "flask", "fastapi", "cloud computing", "aws",
        "git", "linux", "scikit-learn", "transformers", "opencv"
    ],
    "Software Developer": [
        "python", "java", "javascript", "html", "css", "react",
        "nodejs", "sql", "git", "rest api", "docker", "agile",
        "data structures", "algorithms", "object oriented programming",
        "mysql", "mongodb", "linux", "testing", "debugging"
    ],
    "Web Developer": [
        "html", "css", "javascript", "react", "nodejs", "typescript",
        "rest api", "git", "sql", "mongodb", "responsive design",
        "bootstrap", "tailwind", "webpack", "docker", "agile"
    ],
    "Cybersecurity Engineer": [
        "networking", "linux", "python", "penetration testing", "ethical hacking",
        "firewalls", "cryptography", "sql", "risk assessment", "siem",
        "vulnerability assessment", "cloud security", "wireshark", "nmap", "git"
    ],
    "Machine Learning Engineer": [
        "python", "machine learning", "deep learning", "tensorflow", "pytorch",
        "scikit-learn", "feature engineering", "model deployment", "mlops",
        "docker", "kubernetes", "sql", "statistics", "numpy", "pandas",
        "git", "flask", "fastapi", "aws", "data pipelines"
    ],
    "Cloud Engineer": [
        "aws", "azure", "google cloud", "docker", "kubernetes", "terraform",
        "linux", "networking", "python", "ci/cd", "devops", "security",
        "load balancing", "cloud storage", "serverless", "monitoring",
        "bash scripting", "git", "iam", "vpc"
    ],
    "DevOps Engineer": [
        "linux", "docker", "kubernetes", "jenkins", "git", "ci/cd",
        "ansible", "terraform", "aws", "python", "bash scripting",
        "monitoring", "logging", "networking", "security", "agile",
        "nginx", "prometheus", "grafana", "cloud computing"
    ],
    "Database Administrator": [
        "sql", "mysql", "postgresql", "oracle", "mongodb", "database design",
        "backup recovery", "performance tuning", "indexing", "stored procedures",
        "data modeling", "nosql", "redis", "linux", "python",
        "security", "replication", "cloud databases", "sql server", "etl"
    ],
    "Mobile App Developer": [
        "java", "kotlin", "swift", "react native", "flutter", "dart",
        "android", "ios", "rest api", "firebase", "git", "ui design",
        "sql", "javascript", "typescript", "agile", "testing",
        "push notifications", "app deployment", "debugging"
    ],
    "Game Developer": [
        "unity", "unreal engine", "c++", "c#", "python", "game design",
        "3d modeling", "physics simulation", "opengl", "shader programming",
        "git", "algorithms", "data structures", "ai programming",
        "debugging", "javascript", "blender", "animation", "networking", "testing"
    ],
    "UI/UX Designer": [
        "figma", "adobe xd", "sketch", "wireframing", "prototyping",
        "user research", "usability testing", "html", "css", "javascript",
        "responsive design", "typography", "color theory", "interaction design",
        "information architecture", "adobe photoshop", "illustrator",
        "design systems", "accessibility", "agile"
    ],
    "Network Engineer": [
        "networking", "cisco", "routing", "switching", "tcp/ip",
        "firewalls", "vpn", "linux", "python", "network security",
        "wireshark", "dns", "dhcp", "load balancing", "sdwan",
        "ipv6", "bgp", "ospf", "network monitoring", "troubleshooting"
    ],
    "Business Analyst": [
        "requirements gathering", "data analysis", "sql", "excel",
        "power bi", "tableau", "agile", "scrum", "process modeling",
        "stakeholder management", "documentation", "uml", "python",
        "statistics", "business intelligence", "jira", "communication",
        "problem solving", "reporting", "project management"
    ],
    "Full Stack Developer": [
        "html", "css", "javascript", "react", "nodejs", "python",
        "sql", "mongodb", "rest api", "git", "docker", "typescript",
        "redux", "express", "postgresql", "aws", "testing",
        "responsive design", "agile", "debugging"
    ]
}

ROADMAPS = {
    "python": ["Learn Python syntax basics", "Practice with small scripts", "Complete a Python project on GitHub"],
    "sql": ["Learn SELECT, INSERT, UPDATE queries", "Practice on SQLiteOnline.com", "Build a database project"],
    "machine learning": ["Study ML concepts (regression, classification)", "Use scikit-learn tutorials", "Build a prediction model"],
    "tensorflow": ["Install TensorFlow", "Complete TensorFlow beginner tutorials", "Build a neural network model"],
    "pytorch": ["Learn PyTorch tensors", "Follow official PyTorch tutorials", "Build a CNN project"],
    "deep learning": ["Study neural network fundamentals", "Learn backpropagation", "Build a deep learning project"],
    "data visualization": ["Learn matplotlib basics", "Explore Plotly for interactivity", "Create a data dashboard"],
    "docker": ["Understand containerization concepts", "Install Docker and run containers", "Dockerize a Python app"],
    "git": ["Learn git init, commit, push", "Create a GitHub account", "Collaborate on an open-source project"],
    "react": ["Learn JSX and components", "Build a simple React app", "Deploy on Vercel or Netlify"],
    "nlp": ["Study tokenization and stemming", "Use NLTK or spaCy library", "Build a text classification project"],
    "statistics": ["Study mean, median, standard deviation", "Learn probability distributions", "Apply statistics in a data project"],
    "aws": ["Create a free AWS account", "Complete AWS Cloud Practitioner course", "Deploy an app on EC2 or Lambda"],
    "kubernetes": ["Learn container orchestration concepts", "Set up Minikube locally", "Deploy a multi-container app"],
    "rest api": ["Understand HTTP methods (GET, POST)", "Build an API using Flask or FastAPI", "Test with Postman"],
    "javascript": ["Learn JS fundamentals and DOM", "Build interactive web pages", "Complete a JS project"],
    "java": ["Learn Java OOP concepts", "Build console-based applications", "Study data structures in Java"],
    "networking": ["Study OSI model and TCP/IP", "Learn subnetting basics", "Get CompTIA Network+ certification"],
    "linux": ["Learn basic Linux commands", "Practice on a virtual machine", "Complete Linux command line challenges"],
    "opencv": ["Install OpenCV", "Learn image processing basics", "Build a face detection project"],
    "pandas": ["Learn DataFrame operations", "Practice data cleaning tasks", "Analyze a real dataset with pandas"],
    "numpy": ["Learn NumPy arrays and operations", "Practice matrix operations", "Use NumPy in a data project"],
    "tableau": ["Install Tableau Public (free)", "Connect a dataset and build charts", "Publish a dashboard online"],
    "power bi": ["Install Power BI Desktop", "Load and transform data", "Build and publish an interactive report"],
    "flask": ["Learn Flask routing and templates", "Build a simple web app", "Add a REST API endpoint"],
    "fastapi": ["Learn FastAPI basics", "Create REST endpoints", "Deploy a FastAPI app"],
    "cloud computing": ["Learn cloud fundamentals (IaaS, PaaS, SaaS)", "Explore AWS/GCP free tier", "Deploy a project on cloud"],
    "html": ["Learn HTML tags and structure", "Build a personal webpage", "Validate with W3C tools"],
    "css": ["Learn CSS selectors and box model", "Style a webpage project", "Learn Flexbox and Grid"],
    "mongodb": ["Learn NoSQL concepts", "Install MongoDB locally", "Build a CRUD app with MongoDB"],
    "agile": ["Study Scrum and Kanban frameworks", "Use Trello or Jira for project management", "Participate in an Agile sprint"],
    "data structures": ["Learn arrays, linked lists, stacks, queues", "Solve problems on LeetCode", "Study trees and graphs"],
    "algorithms": ["Learn sorting and searching algorithms", "Analyze time and space complexity", "Solve algorithm problems daily"],
    "cryptography": ["Study symmetric and asymmetric encryption", "Learn hashing algorithms", "Implement a basic encryption project"],
    "kotlin": ["Learn Kotlin syntax basics", "Build an Android app", "Publish on Google Play Store"],
    "swift": ["Learn Swift basics", "Build an iOS app", "Publish on Apple App Store"],
    "flutter": ["Install Flutter SDK", "Build a cross-platform app", "Deploy on Android and iOS"],
    "unity": ["Install Unity and learn basics", "Build a simple 2D game", "Publish your game on itch.io"],
    "figma": ["Learn Figma basics and components", "Design a mobile app UI", "Create an interactive prototype"],
    "terraform": ["Learn Infrastructure as Code concepts", "Write basic Terraform scripts", "Deploy cloud infrastructure"],
    "jenkins": ["Install Jenkins locally", "Create a basic CI/CD pipeline", "Automate a deployment workflow"],
    "ansible": ["Learn Ansible playbooks", "Automate server configuration", "Deploy an application with Ansible"],
    "azure": ["Create a free Azure account", "Complete Azure Fundamentals course", "Deploy an app on Azure"],
    "google cloud": ["Create a free GCP account", "Complete Google Cloud Essentials", "Deploy an app on GCP"],
    "typescript": ["Learn TypeScript types and interfaces", "Convert a JS project to TypeScript", "Build a TypeScript app"],
    "react native": ["Learn React Native basics", "Build a simple mobile app", "Test on Android and iOS emulator"],
    "firebase": ["Set up a Firebase project", "Add authentication to an app", "Use Firestore database"],
    "postgresql": ["Install PostgreSQL", "Learn advanced SQL queries", "Build a database-driven app"],
    "redis": ["Install Redis", "Learn key-value operations", "Use Redis for caching in an app"],
    "ci/cd": ["Learn CI/CD concepts", "Set up GitHub Actions pipeline", "Automate testing and deployment"],
    "bash scripting": ["Learn basic bash commands", "Write automation scripts", "Schedule tasks with cron jobs"],
    "penetration testing": ["Learn ethical hacking basics", "Practice on TryHackMe or HackTheBox", "Get CEH certification"],
    "wireshark": ["Install Wireshark", "Capture and analyze network packets", "Identify network issues"],
    "requirements gathering": ["Learn stakeholder interview techniques", "Practice writing user stories", "Create a requirements document"],
    "user research": ["Learn UX research methods", "Conduct user interviews", "Create user personas"],
    "wireframing": ["Learn wireframing principles", "Create wireframes in Figma", "Build a clickable prototype"],
    "unreal engine": ["Install Unreal Engine", "Complete beginner tutorials", "Build a 3D game level"],
    "c++": ["Learn C++ syntax and OOP", "Build console applications", "Study memory management"],
    "c#": ["Learn C# basics", "Build a .NET application", "Use C# in Unity game development"],
    "power bi": ["Install Power BI Desktop", "Load and transform data", "Build and publish an interactive report"],
    "excel": ["Learn Excel formulas and functions", "Build pivot tables and charts", "Automate tasks with macros"],
    "jira": ["Learn Jira project management", "Create and manage sprints", "Track issues and bugs"],
    "uml": ["Learn UML diagram types", "Draw use case diagrams", "Create class and sequence diagrams"],
}