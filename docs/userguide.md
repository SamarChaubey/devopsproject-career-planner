# DevOps Career Planner - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Dashboard](#dashboard)
3. [Skill Tracker](#skill-tracker)
4. [Learning Roadmap](#learning-roadmap)
5. [Goal Management](#goal-management)
6. [Resources](#resources)
7. [FAQ](#faq)

## Getting Started

### Installation

#### Using Docker (Easiest)
1. Install Docker Desktop from docker.com
2. Clone the project repository
3. Navigate to the project folder
4. Run: `docker-compose up --build`
5. Open browser and go to: `http://localhost:8501`

#### Using Python Directly
1. Install Python 3.8 or higher
2. Clone the project repository
3. Navigate to the project folder
4. Install dependencies: `pip install -r requirements.txt`
5. Run: `streamlit run src/main/app.py`
6. Opens automatically at: `http://localhost:8501`

### First Time Setup
- The application creates a `career_progress.json` file on first run
- No login required - all data is stored locally
- Your progress is saved automatically

## Dashboard

### What You See
The Dashboard gives you a quick overview of your DevOps learning journey:

**Key Metrics:**
- **Skills Tracked:** Total number of skills you're learning
- **Skills Completed:** Number of skills you've mastered
- **Active Goals:** Number of current career objectives

**Skill Progress:**
- Shows completion status for each category
- Displays as "Completed/Total" (e.g., "3/5")

### How to Use
1. Access Dashboard from the sidebar
2. Review your progress metrics
3. Identify areas needing attention
4. Set new goals for underrepresented areas

## Skill Tracker

### Overview
Track your progress across 8 DevOps skill categories:

1. **Version Control** - Git, GitHub, GitLab
2. **CI/CD** - Jenkins, GitHub Actions, CircleCI
3. **Containerization** - Docker, container security
4. **Orchestration** - Kubernetes, Helm
5. **Infrastructure as Code** - Terraform, Ansible, Puppet
6. **Cloud Platforms** - AWS, Azure, GCP
7. **Monitoring & Logging** - Prometheus, Grafana, ELK
8. **Security** - Network security, secret management

### How to Use

**Step 1: Select a Category**
- Click the "Select Skill Category" dropdown
- Choose any DevOps skill area

**Step 2: Mark Skills**
- See all skills in that category
- Check the ✓ box to mark skill as completed
- Uncheck to mark as in-progress

**Step 3: Track Progress**
- Progress saves automatically
- All changes appear immediately
- Return anytime to update

**Tips:**
- Start with one category
- Complete skills progressively
- Move to next category once done
- Progression: Beginner → Intermediate → Advanced

## Learning Roadmap

### Recommended Learning Path

The roadmap is divided into 4 phases designed for 24 weeks of learning:

### Phase 1: Fundamentals (Weeks 1-4)
**What You'll Learn:**
- Version Control with Git and GitHub
- Linux command line basics
- Basic scripting (Bash/Python)

**Time Commitment:** 4 weeks (10-15 hours/week)

### Phase 2: Core DevOps (Weeks 5-12)
**What You'll Learn:**
- Docker containerization
- CI/CD concepts and tools
- Jenkins or GitHub Actions setup
- Basic automation

**Time Commitment:** 8 weeks (15-20 hours/week)

### Phase 3: Advanced (Weeks 13-20)
**What You'll Learn:**
- Kubernetes basics and deployment
- Infrastructure as Code (Terraform/Ansible)
- Cloud platforms (AWS/Azure)
- Advanced automation

**Time Commitment:** 8 weeks (15-20 hours/week)

### Phase 4: Specialization (Weeks 21+)
**Choose One Focus Area:**
- **Security Focus:** DevOps Security, Secret Management
- **Monitoring Focus:** Prometheus, Grafana, Observability
- **Advanced Cloud:** Multi-cloud, Advanced K8s

**Time Commitment:** 4+ weeks (flexible)

### How to Use the Roadmap
1. Start with Phase 1 fundamentals
2. Progress through phases sequentially
3. Adjust timeline based on your pace
4. Use Skill Tracker to mark progress
5. Reference Resources for learning materials

## Goal Management

### Why Set Goals?
Goals provide direction and motivation for your DevOps learning journey.

### How to Create a Goal

**Step 1: Enter Goal Details**
- Click "Add New Goal" section
- Type a clear goal title (e.g., "Complete Kubernetes Certification")
- Select a target date when you want to achieve it
- Add a detailed description (optional but recommended)

**Step 2: Submit**
- Click "➕ Add Goal" button
- Goal appears in your goals list

**Example Goals:**
- "Master Docker containerization by May 2026"
- "Implement CI/CD pipeline with Jenkins by April 2026"
- "Deploy Kubernetes cluster by June 2026"
- "Achieve AWS Solutions Architect certification"

### Tracking Goals

**View Your Goals:**
- Goals appear in order of target date
- Each goal shows deadline and description
- Click to expand and see full details

**Mark as Completed:**
- Check "Mark as completed" when achieved
- Completed goals show visual indication
- Continue new goals immediately

**Delete Goals:**
- Click "🗑️ Delete" to remove old goals
- Useful for archiving completed objectives

### Goal Management Tips
- Set 2-3 goals per month
- Make goals specific and measurable
- Include skills from different categories
- Review goals weekly

## Resources

### Resource Categories
Each DevOps skill category includes:
- **Key Skills:** What you'll learn
- **Recommended Resources:** Books, courses, documentation
- **Learning Platforms:** Where to find materials

### Available Resources

**Official Sources:**
- Official product documentation (always best!)
- GitHub repositories
- YouTube tutorials
- Blog posts and articles

**Learning Platforms:**
- **Udemy** - Affordable, hands-on courses
- **Linux Academy / A Cloud Guru** - Interactive labs
- **Pluralsight** - Enterprise learning paths
- **Coursera** - University-level courses
- **YouTube** - Free video tutorials

### How to Use Resources

**Step 1: Choose a Skill Category**
- Click Resources tab
- Find your target skill area

**Step 2: Expand the Category**
- Click on any skill category to expand
- See recommended resources
- Read about key skills

**Step 3: Follow Learning Path**
- Use resources in order
- Start with official docs
- Try hands-on labs
- Watch video tutorials
- Join communities

## FAQ

### Q: How do I save my progress?
**A:** Progress saves automatically when you make changes. No need to manually save!

### Q: Can I delete my progress?
**A:** Yes, you can delete the `career_progress.json` file to start fresh. This resets all data.

### Q: How long does it take to complete?
**A:** The full roadmap takes 20-24 weeks of consistent learning (10-20 hours/week). Adjust based on your pace.

### Q: Can I skip phases?
**A:** Not recommended. Phase 1 fundamentals are essential before moving forward. Each phase builds on previous knowledge.

### Q: What if I work full-time?
**A:** Adjust timelines accordingly:
- Part-time learning: Double the timeline (40-50 weeks)
- Weekend learning: 6-8 months
- Evening sessions: 4-5 hours/week is achievable

### Q: Can I do multiple categories simultaneously?
**A:** Yes! You can work on skills from any category. The roadmap suggests a path, but you control your pace.

### Q: Do I need an internet connection?
**A:** Only to download resources and access external platforms. The application itself works offline.

### Q: Can I export my progress?
**A:** Currently, progress is in `career_progress.json`. You can copy this file for backup.

### Q: What if I'm new to DevOps?
**A:** Start with the roadmap's Phase 1. It covers all fundamentals needed. No prior experience required!

### Q: How often should I update my progress?
**A:** Weekly is optimal. Mark skills as you complete them. Update goals based on achievements.

### Q: Can I use this on mobile?
**A:** Yes! The application is responsive. Works on phones, tablets, and desktops.

### Q: Is there a certification path?
**A:** The application covers fundamentals for industry certifications like:
- AWS Certified DevOps Engineer
- Kubernetes Application Developer (CKAD)
- HashiCorp Certified: Terraform Associate
- Linux Foundation Certified Administrator (LFCA)

## Tips for Success

✓ **Start Simple:** Master one skill before moving to the next  
✓ **Practice Hands-On:** Don't just watch videos - build projects  
✓ **Set Milestones:** Break goals into smaller achievable targets  
✓ **Join Communities:** Connect with other learners  
✓ **Review Regularly:** Check your dashboard weekly  
✓ **Stay Consistent:** Regular study beats cramming  
✓ **Build Projects:** Apply learning to real problems  
✓ **Document Progress:** Note what you've learned  

---

**Happy Learning! 🚀**

For more information, see the [README.md](../README.md) and [Design Document](designdocument.md)

