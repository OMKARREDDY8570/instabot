import random

def generate_fake_attendance(roll):
    seed = sum(ord(c) for c in roll)
    random.seed(seed)

    overall = round(random.uniform(65, 90), 2)
    attended = random.randint(300, 450)
    total = random.randint(450, 600)

    needed = max(0, int((0.75 * total - attended)))

    subjects = [
        ("APTITUDE", random.uniform(70, 90)),
        ("SOFT SKILLS", random.uniform(75, 95)),
        ("JAVA", random.uniform(60, 80)),
    ]

    subject_text = "\n".join([
        f"- {name}: {round(val,2)}%" for name, val in subjects
    ])

    return f"""📊 Attendance Report

ID: {roll}

Overall: {overall}%
Classes: {attended} / {total}

⚠️ Need {needed} more classes to reach 75%

Subjects:
{subject_text}
"""
