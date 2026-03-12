import streamlit as st
import pandas as pd
from datetime import datetime
import json
import os

# Page configuration
st.set_page_config(
    page_title="DevOps Career Planner",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 16px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# Data storage file
DATA_FILE = "career_progress.json"

def load_progress():
    """Load user progress from file"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return {"skills": {}, "goals": [], "last_updated": None}

def save_progress(data):
    """Save user progress to file"""
    data["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_proficiency_level(completed_skills):
    """Calculate proficiency level based on number of completed skills"""
    if completed_skills <= 5:
        return "Beginner", completed_skills, 5
    elif completed_skills <= 15:
        return "Intermediate", completed_skills - 5, 10
    else:
        return "Proficient", completed_skills - 15, float('inf')

def get_proficiency_emoji(level):
    """Get emoji for proficiency level"""
    emojis = {
        "Beginner": "🌱",
        "Intermediate": "📈",
        "Proficient": "🏆"
    }
    return emojis.get(level, "📚")

def reset_progress():
    """Reset all progress data"""
    default_data = {"skills": {}, "goals": [], "last_updated": None}
    save_progress(default_data)
    return default_data

# DevOps Skills Framework
DEVOPS_SKILLS = {
    "Version Control": {
        "skills": ["Git", "GitHub", "GitLab", "Bitbucket"],
        "resources": ["Pro Git book", "GitHub Learning Lab", "Atlassian Git tutorials"]
    },
    "CI/CD": {
        "skills": ["Jenkins", "GitHub Actions", "GitLab CI", "CircleCI"],
        "resources": ["Jenkins documentation", "GitHub Actions docs", "GitLab CI/CD"]
    },
    "Containerization": {
        "skills": ["Docker", "Container Security", "Image Optimization"],
        "resources": ["Docker documentation", "Docker Deep Dive book", "Linux Academy"]
    },
    "Orchestration": {
        "skills": ["Kubernetes", "Helm", "Service Mesh"],
        "resources": ["Kubernetes official docs", "Helm documentation", "CNCF courses"]
    },
    "Infrastructure as Code": {
        "skills": ["Terraform", "Ansible", "CloudFormation", "Puppet"],
        "resources": ["Terraform documentation", "Ansible official docs", "HashiCorp Learn"]
    },
    "Cloud Platforms": {
        "skills": ["AWS", "Azure", "GCP", "Multi-cloud"],
        "resources": ["AWS documentation", "Azure Learn", "Google Cloud training"]
    },
    "Monitoring & Logging": {
        "skills": ["Prometheus", "Grafana", "ELK Stack", "Datadog"],
        "resources": ["Prometheus docs", "Grafana tutorials", "ELK Stack guide"]
    },
    "Security": {
        "skills": ["Network Security", "Secret Management", "Vulnerability Scanning"],
        "resources": ["OWASP resources", "DevOps Security handbook", "CIS benchmarks"]
    }
}

# Main App
def main():
    st.title("🚀 DevOps Career Planner")
    st.markdown("Your personal guide to mastering DevOps skills and tracking your learning journey")
    
    # Load data
    progress_data = load_progress()
    
    # Sidebar navigation
    st.sidebar.markdown("## Navigation")
    tab = st.sidebar.radio(
        "Select a section:",
        ["Dashboard", "Skill Tracker", "Learning Roadmap", "Goals", "Resources"]
    )
    
    # Reset button in sidebar
    st.sidebar.markdown("---")
    st.sidebar.markdown("## Settings")
    
    if st.sidebar.button("🔄 Reset All Progress", key="reset_button"):
        st.sidebar.warning("⚠️ This will delete ALL your progress!")
        col1, col2 = st.sidebar.columns(2)
        with col1:
            if st.button("✓ Confirm Reset", key="confirm_reset"):
                reset_progress()
                st.sidebar.success("✓ Progress reset successfully!")
                st.rerun()
        with col2:
            if st.button("✗ Cancel", key="cancel_reset"):
                st.sidebar.info("Reset cancelled")
    
    if tab == "Dashboard":
        show_dashboard(progress_data)
    elif tab == "Skill Tracker":
        show_skill_tracker(progress_data)
    elif tab == "Learning Roadmap":
        show_roadmap(progress_data)
    elif tab == "Goals":
        show_goals(progress_data)
    elif tab == "Resources":
        show_resources(progress_data)

def show_dashboard(data):
    """Dashboard overview"""
    st.header("📊 Your DevOps Career Dashboard")
    
    # Calculate metrics
    total_skills = sum(len(skills) for skills in data.get("skills", {}).values())
    completed_skills = sum(1 for skill_list in data.get("skills", {}).values() 
                          for skill in skill_list if skill.get("completed", False))
    total_goals = len(data.get("goals", []))
    
    # Get proficiency level
    proficiency_level, skills_in_level, skills_to_next = get_proficiency_level(completed_skills)
    emoji = get_proficiency_emoji(proficiency_level)
    
    # Proficiency Level Display
    st.subheader(f"{emoji} Your Current Level: {proficiency_level}")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Skills Tracked", total_skills)
    
    with col2:
        st.metric("Skills Completed", completed_skills)
    
    with col3:
        st.metric("Active Goals", total_goals)
    
    # Proficiency Progress Bar
    st.markdown("### 📊 Proficiency Progression")
    
    if proficiency_level == "Proficient":
        st.success(f"🏆 You've reached Proficient level! ({completed_skills} skills completed)")
        st.progress(1.0)
        st.write(f"**Proficient Status:** You are a master DevOps professional with {completed_skills} skills!")
    else:
        if proficiency_level == "Beginner":
            next_level = "Intermediate"
            skills_needed = 6 - completed_skills
            progress_pct = completed_skills / 5
        else:  # Intermediate
            next_level = "Proficient"
            skills_needed = 16 - completed_skills
            progress_pct = (completed_skills - 5) / 10
        
        st.progress(progress_pct)
        st.write(f"**Current Level:** {proficiency_level}")
        st.write(f"**Progress:** {skills_in_level} out of {min(10, skills_to_next)} skills")
        st.write(f"**Next Level:** {next_level} ({skills_needed} more skills needed)")
    
    # Progress Overview by Category
    st.subheader("📈 Skill Progress by Category")
    if data.get("skills"):
        progress_dict = {}
        for category, skills in data.get("skills", {}).items():
            if skills:
                completed = sum(1 for s in skills if s.get("completed", False))
                progress_dict[category] = f"{completed}/{len(skills)}"
        
        if progress_dict:
            df_progress = pd.DataFrame(list(progress_dict.items()), columns=["Category", "Progress"])
            st.dataframe(df_progress, use_container_width=True)
        else:
            st.info("No skills tracked yet. Start by visiting the Skill Tracker section!")
    else:
        st.info("No skills tracked yet. Start by visiting the Skill Tracker section!")
    
    # Recent Updates
    if data.get("last_updated"):
        st.caption(f"Last updated: {data.get('last_updated')}")

def show_skill_tracker(data):
    """Skill tracking interface"""
    st.header("🎯 Skill Tracker")
    
    if "skills" not in data:
        data["skills"] = {}
    
    # Show current proficiency level
    completed_skills = sum(1 for skill_list in data.get("skills", {}).values() 
                          for skill in skill_list if skill.get("completed", False))
    proficiency_level, _, _ = get_proficiency_level(completed_skills)
    emoji = get_proficiency_emoji(proficiency_level)
    
    st.info(f"{emoji} **Current Level: {proficiency_level}** ({completed_skills} skills completed)")
    
    # Select category
    selected_category = st.selectbox("Select Skill Category:", list(DEVOPS_SKILLS.keys()))
    
    if selected_category:
        category_skills = DEVOPS_SKILLS[selected_category]["skills"]
        
        st.subheader(f"Skills in {selected_category}")
        
        # Initialize skills for this category if not exists
        if selected_category not in data["skills"]:
            data["skills"][selected_category] = []
        
        # Display skills with checkboxes
        current_skills = {s["name"]: s for s in data["skills"][selected_category]}
        
        for skill in category_skills:
            is_completed = current_skills.get(skill, {}).get("completed", False)
            is_tracked = current_skills.get(skill, {}) != {}
            
            if st.checkbox(label=skill, value=is_completed, key=f"complete_{skill}"):
                # Mark as completed
                if skill not in current_skills:
                    data["skills"][selected_category].append({
                        "name": skill,
                        "completed": True,
                        "level": "Intermediate",
                        "date_completed": datetime.now().strftime("%Y-%m-%d")
                    })
                else:
                    for s in data["skills"][selected_category]:
                        if s["name"] == skill:
                            s["completed"] = True
            else:
                if skill not in current_skills:
                    data["skills"][selected_category].append({
                        "name": skill,
                        "completed": False,
                        "level": "Beginner",
                        "date_started": datetime.now().strftime("%Y-%m-%d")
                    })
                else:
                    for s in data["skills"][selected_category]:
                        if s["name"] == skill:
                            s["completed"] = False
        
        save_progress(data)
        st.success("✓ Progress saved!")

def show_roadmap(data):
    """Learning roadmap"""
    st.header("🛣️ DevOps Learning Roadmap")
    
    st.markdown("""
    ### Recommended Learning Path
    
    **Phase 1: Fundamentals (Weeks 1-4)**
    - Version Control (Git/GitHub)
    - Linux Basics
    - Scripting (Bash/Python)
    
    **Phase 2: Core DevOps (Weeks 5-12)**
    - Docker & Containerization
    - CI/CD Concepts
    - Jenkins or GitHub Actions
    
    **Phase 3: Advanced (Weeks 13-20)**
    - Kubernetes Basics
    - Infrastructure as Code (Terraform/Ansible)
    - Cloud Platforms (AWS/Azure)
    
    **Phase 4: Specialization (Weeks 21+)**
    - Choose: Security, Monitoring, or Advanced Cloud
    - Real-world projects
    - Certifications
    """)
    
    # Suggested learning duration
    st.subheader("⏱️ Estimated Timeline")
    timeline_data = {
        "Phase": ["Fundamentals", "Core DevOps", "Advanced", "Specialization"],
        "Duration": ["4 weeks", "8 weeks", "8 weeks", "4+ weeks"],
        "Focus": ["Basics", "Practical Tools", "Orchestration", "Expert Level"]
    }
    st.dataframe(pd.DataFrame(timeline_data), use_container_width=True)

def show_goals(data):
    """Goal management"""
    st.header("🎯 Career Goals")
    
    if "goals" not in data:
        data["goals"] = []
    
    # Add new goal
    st.subheader("Add New Goal")
    
    col1, col2 = st.columns(2)
    with col1:
        goal_title = st.text_input("Goal Title")
    with col2:
        goal_deadline = st.date_input("Target Date")
    
    goal_description = st.text_area("Description")
    
    if st.button("➕ Add Goal"):
        if goal_title:
            data["goals"].append({
                "title": goal_title,
                "description": goal_description,
                "deadline": goal_deadline.strftime("%Y-%m-%d"),
                "created": datetime.now().strftime("%Y-%m-%d"),
                "completed": False
            })
            save_progress(data)
            st.success("Goal added!")
            st.rerun()
    
    # Display goals
    if data.get("goals"):
        st.subheader("Your Goals")
        for i, goal in enumerate(data["goals"]):
            with st.expander(f"📌 {goal['title']} - {goal['deadline']}"):
                st.write(f"**Description:** {goal.get('description', 'N/A')}")
                
                col1, col2 = st.columns(2)
                with col1:
                    if st.checkbox("Mark as completed", value=goal.get("completed", False), key=f"goal_{i}"):
                        data["goals"][i]["completed"] = True
                        save_progress(data)
                        st.rerun()
                
                with col2:
                    if st.button("🗑️ Delete", key=f"delete_goal_{i}"):
                        data["goals"].pop(i)
                        save_progress(data)
                        st.rerun()
    else:
        st.info("No goals set yet. Create your first goal above!")

def show_resources(data):
    """Learning resources"""
    st.header("📚 Learning Resources")
    
    st.markdown("### DevOps Learning Resources by Category")
    
    for category, info in DEVOPS_SKILLS.items():
        with st.expander(f"📖 {category}"):
            st.write("**Key Skills:**")
            for skill in info["skills"]:
                st.write(f"• {skill}")
            
            st.write("\n**Recommended Resources:**")
            for resource in info["resources"]:
                st.write(f"• {resource}")
    
    st.markdown("""
    ### Popular Learning Platforms
    
    - **Udemy** - Affordable DevOps courses
    - **Linux Academy / A Cloud Guru** - Hands-on labs
    - **Pluralsight** - Enterprise learning
    - **Coursera** - University-level courses
    - **Official Documentation** - Best source of truth
    """)

if __name__ == "__main__":
    main()
