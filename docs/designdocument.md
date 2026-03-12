# DevOps Career Planner - Design Document

## 1. System Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────┐
│      Streamlit Web Application          │
│  (User Interface & Business Logic)      │
├─────────────────────────────────────────┤
│         Python Application              │
│  ├─ Dashboard Module                    │
│  ├─ Skill Tracker Module                │
│  ├─ Roadmap Module                      │
│  ├─ Goal Manager Module                 │
│  └─ Resources Module                    │
├─────────────────────────────────────────┤
│    Data Persistence Layer (JSON)        │
│  ├─ career_progress.json                │
│  └─ User progress data                  │
└─────────────────────────────────────────┘
```

## 2. Data Model

### Career Progress Data Structure

```json
{
  "skills": {
    "Version Control": [
      {
        "name": "Git",
        "completed": true,
        "level": "Intermediate",
        "date_started": "2026-03-01",
        "date_completed": "2026-03-15"
      }
    ]
  },
  "goals": [
    {
      "title": "Master Kubernetes",
      "description": "Learn K8s orchestration",
      "created": "2026-03-01",
      "deadline": "2026-06-01",
      "completed": false
    }
  ],
  "last_updated": "2026-03-12 10:30:00"
}
```

## 3. Module Design

### Module 1: Dashboard
**Purpose:** Display career progress overview  
**Features:**
- Total skills tracked counter
- Skills completed counter
- Active goals tracker
- Progress by category
- Last updated timestamp

**Data Requirements:**
- All skills from all categories
- Completion status
- Goal count

### Module 2: Skill Tracker
**Purpose:** Track learning progress across domains  
**Features:**
- Category selection dropdown
- Skill selection with checkboxes
- Proficiency level tracking
- Completion marking
- Date tracking

**Data Requirements:**
- 8 skill categories
- 4-5 skills per category
- User progress per skill

### Module 3: Learning Roadmap
**Purpose:** Provide structured learning path  
**Features:**
- 4-phase learning path
- Phase descriptions
- Timeline estimates
- Skill recommendations per phase
- Progress alignment

**Data Requirements:**
- Phase definitions
- Duration estimates
- Skill progressions

### Module 4: Goal Management
**Purpose:** Track career objectives  
**Features:**
- Create new goals
- Set target dates
- Add descriptions
- Mark completion
- Delete goals
- View goal details

**Data Requirements:**
- Goal title, description
- Deadline dates
- Completion status
- Creation date

### Module 5: Resources
**Purpose:** Provide learning materials  
**Features:**
- Resource categorization
- Skill-based resource lookup
- Platform recommendations
- External links (metadata)
- Course suggestions

**Data Requirements:**
- Resource mappings
- Learning platforms
- Official documentation links

## 4. Design Patterns

### Data Persistence Pattern
```python
def load_progress() -> dict
def save_progress(data: dict) -> None
```

Load/save JSON file with user progress. All changes persist across sessions.

### Module Structure
Each feature is a separate function:
- `show_dashboard()`
- `show_skill_tracker()`
- `show_roadmap()`
- `show_goals()`
- `show_resources()`

### State Management
Streamlit manages UI state. Data persists in JSON file.

## 5. User Interface Design

### Layout
- **Sidebar Navigation:** Main menu
- **Main Content Area:** Dynamic feature display
- **Responsive Columns:** Dashboard metrics in columns
- **Expandable Cards:** Goal and resource details

### Color Scheme
- Primary: #FF6347 (Tomato Red)
- Background: #FFFFFF (White)
- Secondary: #F0F2F6 (Light Gray)
- Text: #262730 (Dark Gray)

### Typography
- Sans-serif font family
- Large headings for sections
- Readable body text

## 6. Database Schema

### JSON Structure
```
career_progress.json
├─ skills (object)
│  ├─ [Category] (array)
│  │  └─ [Skill Object]
│  │     ├─ name (string)
│  │     ├─ completed (boolean)
│  │     ├─ level (string)
│  │     ├─ date_started (string)
│  │     └─ date_completed (string)
├─ goals (array)
│  └─ [Goal Object]
│     ├─ title (string)
│     ├─ description (string)
│     ├─ deadline (string)
│     ├─ created (string)
│     └─ completed (boolean)
└─ last_updated (string)
```

## 7. Security Considerations

- **No sensitive data:** No passwords or credentials stored
- **Input validation:** Text inputs validated before saving
- **Local storage:** Data stored locally in JSON file
- **No external APIs:** Self-contained application
- **File permissions:** Standard OS file permissions

## 8. Performance Considerations

- **Load time:** < 2 seconds with Streamlit
- **Memory usage:** Minimal (in-memory DataFrame)
- **Storage:** Small JSON file (< 1 MB per user)
- **Caching:** Streamlit's @st.cache decorator for functions

## 9. Scalability Design

- **Vertical scaling:** Can handle more skills/goals
- **File I/O:** Efficient JSON serialization
- **UI responsiveness:** Streamlit handles rendering

## 10. Technology Justifications

| Technology | Reason |
|-----------|--------|
| **Streamlit** | Rapid development, interactive UI, no frontend knowledge needed |
| **Python** | Easy to learn, large ecosystem, suitable for web apps |
| **JSON** | Simple persistence, human-readable, native Python support |
| **Docker** | Containerization, consistent deployments, isolation |
| **Pandas** | Data manipulation, analytics, visualization |

## 11. Deployment Architecture

### Docker Setup
```
Dockerfile
├─ Base Image: python:3.11-slim
├─ Dependencies: requirements.txt
├─ Copy: src/main/app.py
└─ Run: streamlit run app.py

docker-compose.yml
├─ Service: devops-planner
├─ Port: 8501 → 8501
├─ Volume: . → /app
└─ Network: devops-network
```

## 12. API Design

### No REST API (Single-page app)
- All interactions through Streamlit UI
- Data persisted to JSON file
- No external API calls

## 13. Error Handling

- **File not found:** Create new file with default structure
- **JSON parsing errors:** Validate before loading
- **User input errors:** Validate text inputs
- **Streamlit errors:** Graceful error messages

---

**Last Updated:** March 2026
