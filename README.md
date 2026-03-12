# DevOps Career Planner

**Student Name:** Samar Chaubey  
**Registration No:** 23FE10CSE00442  
**Course:** CSE3253 DevOps [PE6]  
**Semester:** VI (2025-2026)  
**Project Type:** Python Streamlit Web Application  
**Difficulty:** Intermediate  

## 📋 Project Overview

### Problem Statement
DevOps professionals need a structured approach to track their learning journey, manage skill development, and plan their career growth across multiple DevOps domains. This project provides an interactive platform to organize learning goals, track progress across 8 key DevOps skill categories, and access curated learning resources.

### Objectives
- [x] Create an intuitive web interface for career planning and skill tracking
- [x] Provide a comprehensive DevOps skill framework with 8 major categories
- [x] Enable users to track learning progress and set career goals
- [x] Deliver a recommended learning roadmap for DevOps professionals
- [x] Aggregate curated learning resources for each skill area

### Key Features
- **Dashboard** - Overview of skills progress and career metrics
- **Skill Tracker** - Mark progress across 8 DevOps skill categories
- **Learning Roadmap** - Structured 4-phase learning path with timelines
- **Goal Management** - Set, track, and complete career objectives
- **Resource Library** - Curated learning materials for each skill area
- **Persistent Storage** - JSON-based progress tracking

## 🛠️ Technology Stack

### Core Technologies
- **Programming Language:** Python 3.8+
- **Framework:** Streamlit (web UI framework)
- **Data Storage:** JSON file-based persistence
- **Data Processing:** Pandas

### DevOps Tools
- **Version Control:** Git
- **Containerization:** Docker
- **Container Orchestration:** Docker Compose

## 🚀 Getting Started

### Prerequisites
- Docker Desktop v20.10+ OR Python 3.8+
- Git 2.30+
- 512 MB RAM minimum

### Installation

#### Option 1: Docker (Recommended)

Clone the repository:
```bash
git clone https://github.com/SamarChaubey/devopsproject-career-planner.git
cd devopsproject-career-planner
```

Build and run using Docker Compose:
```bash
docker-compose up --build
```

Access the application:
- Web Interface: http://localhost:8501

#### Option 2: Local Python Installation

Clone the repository:
```bash
git clone https://github.com/SamarChaubey/devopsproject-career-planner.git
cd devopsproject-career-planner
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the application:
```bash
streamlit run src/main/app.py
```

Access the application:
- Web Interface: http://localhost:8501

## 📂 Project Structure

```
devopsproject-career-planner/
│
├── README.md                               Main project documentation
├── .gitignore                              Git ignore file
├── LICENSE                                 MIT License
├── requirements.txt                        Python dependencies
│
├── src/
│   └── main/
│       └── app.py                         Streamlit application (main entry point)
│
├── docs/
│   └── [Documentation files]
│
└── infrastructure/
    └── docker/
        ├── Dockerfile                      Docker image definition
        └── docker-compose.yml              Multi-container setup
```

## ⚙️ Configuration

### Environment Setup

Create a `.env` file (optional) in the root directory:
```bash
APP_ENV=development
STREAMLIT_SERVER_PORT=8501
```

### Key Files
- `src/main/app.py` - Main application logic
- `Dockerfile` - Container image definition
- `docker-compose.yml` - Docker Compose configuration
- `requirements.txt` - Python package dependencies

## 📊 DevOps Skill Categories

The application covers 8 core DevOps skill areas:

1. **Version Control** - Git, GitHub, GitLab, Bitbucket
2. **CI/CD** - Jenkins, GitHub Actions, GitLab CI, CircleCI
3. **Containerization** - Docker, Container Security, Image Optimization
4. **Orchestration** - Kubernetes, Helm, Service Mesh
5. **Infrastructure as Code** - Terraform, Ansible, CloudFormation, Puppet
6. **Cloud Platforms** - AWS, Azure, GCP, Multi-cloud
7. **Monitoring & Logging** - Prometheus, Grafana, ELK Stack, Datadog
8. **Security** - Network Security, Secret Management, Vulnerability Scanning

## 📈 Performance Metrics

| Metric | Target | Current |
|--------|--------|---------|
| Application Load Time | < 2 sec | [Your time] |
| Responsive Design | All screens | ✓ |
| Data Persistence | JSON file | ✓ |
| Deployment Time | < 5 min | [Your time] |

## 📚 Usage Guide

### Dashboard
View your overall progress at a glance with skill completion metrics and goal tracking.

### Skill Tracker
- Select a skill category
- Mark individual skills as completed
- Track your proficiency level progression

### Learning Roadmap
Follow a 4-phase structured learning path:
- Phase 1 (4 weeks): Fundamentals
- Phase 2 (8 weeks): Core DevOps
- Phase 3 (8 weeks): Advanced Topics
- Phase 4 (4+ weeks): Specialization

### Goal Management
- Create career objectives with deadlines
- Track progress towards your goals
- Mark goals as completed

### Resources
- Browse learning materials by skill category
- Access recommended platforms and courses
- Find official documentation links

## 🐳 Docker Commands

Build the Docker image:
```bash
docker build -t devopsproject-career-planner:latest .
```

Run container:
```bash
docker run -p 8501:8501 devopsproject-career-planner:latest
```

Using Docker Compose:
```bash
docker-compose up                    # Start application
docker-compose down                  # Stop application
docker-compose up --build           # Rebuild image
```

## 📝 Git Workflow

Branch naming convention:
```
main                    └── Production branch
├── feature/dashboard       └── New features
├── feature/skill-tracker
└── hotfix/urgent-fix       └── Emergency fixes
```

Commit convention:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `chore:` Maintenance tasks

## 🔐 Security Measures
- Input validation for user entries
- Secure JSON data handling
- No sensitive data in version control
- Environment-based configuration

## 📖 Documentation

- **User Guide:** [docs/userguide.md](docs/userguide.md)
- **Project Plan:** [docs/projectplan.md](docs/projectplan.md)
- **Design Document:** [docs/designdocument.md](docs/designdocument.md)

## 🎯 Key Features Explained

### Progressive Skill Tracking
Track your journey from beginner to advanced proficiency across all DevOps domains.

### Personalized Learning Path
Dynamic roadmap adjusts based on your current skill level and learning pace.

### Goal-Oriented Learning
Set specific career objectives and monitor progress towards achieving them.

### Resource Aggregation
Curated learning materials from official sources and industry leaders.

### Persistent Progress
All progress is saved locally, allowing you to pick up where you left off.

## 🚧 Development Workflow

```
1. Clone repository
2. Create feature branch
3. Make changes locally
4. Test using Docker Compose
5. Commit with semantic messages
6. Push to GitHub
7. Create Pull Request
8. Merge to main after review
```

## ✅ Deployment Checklist

- [ ] All features tested locally
- [ ] Docker image builds successfully
- [ ] Docker Compose runs without errors
- [ ] Application accessible on http://localhost:8501
- [ ] All skill categories load correctly
- [ ] Progress saves and loads properly
- [ ] Documentation is complete

## 📞 Support

For issues or questions:
1. Check existing documentation
2. Review the application's built-in Help section
3. Visit the GitHub Issues page

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🎓 Learnings

This project demonstrates:
- Streamlit framework for rapid web app development
- Python data persistence patterns
- Responsive UI design principles
- Docker containerization best practices
- Git workflow and version control

## 🙏 Acknowledgments

- Streamlit community for excellent documentation
- DevOps community resources and expertise
- Course instructors and peers

---

**Last Updated:** March 2026
