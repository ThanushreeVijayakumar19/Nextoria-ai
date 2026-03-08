
from skill_database import ROADMAPS


def generate_roadmap(missing_skills):
    """Generate a structured roadmap for missing skills."""
    roadmap = {}
    for skill in missing_skills:
        skill_lower = skill.lower()
        if skill_lower in ROADMAPS:
            roadmap[skill] = ROADMAPS[skill_lower]
        else:
            roadmap[skill] = [
                f"Search for '{skill}' beginner tutorials on YouTube",
                f"Find a free course on Coursera or Udemy for '{skill}'",
                f"Build a small project using '{skill}' and add it to GitHub"
            ]
    return roadmap