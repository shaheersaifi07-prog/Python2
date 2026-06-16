import json
import re

print("🔄 Starting Advanced Automated CV Modifier Layer...")

# 1. Report read karo
try:
    with open('job_analysis_report.json', 'r', encoding='utf-8') as f:
        report_data = json.load(f)
except FileNotFoundError:
    print("❌ Error: 'job_analysis_report.json' nahi mili! Pehle bridge script chalao.")
    exit()

tailored_bullets = report_data.get('tailored_bullets', [])

if not tailored_bullets:
    print("⚠️ Warning: JSON mein koi tailored_bullets nahi miley!")
    exit()

# Bullets ko ek proper formatted text block mein convert karo
# Har bullet ke shuru mein hum '-' laga rahe hain aur nayi line de rahe hain
bullets_text = "\n".join([f"- {bullet}" for bullet in tailored_bullets])

# 2. Original Resume read karo
try:
    with open('resume.txt', 'r', encoding='utf-8') as f:
        resume_content = f.read()
except FileNotFoundError:
    print("❌ Error: 'resume.txt' nahi mili!")
    exit()

# 3. Regex Advanced Target Matching
# Yeh check karega ke kya hamara marker file mein maujood hai
marker = "[AI_GENERATED_POINTS_HERE]"

if marker in resume_content:
    # Marker ko naye bullets se replace kar do
    updated_content = resume_content.replace(marker, bullets_text)
    print("🎯 Target marker found! Injected tailored bullets inside the section.")
else:
    # Agar marker na mile, to safely end mein append kar do (fallback)
    updated_content = resume_content + "\n\n### AI Optimized Highlights:\n" + bullets_text
    print("⚠️ Marker nahi mila, isliye points CV ke end mein append kar diye hain.")

# 4. Save the Final Output
with open('updated_resume.txt', 'w', encoding='utf-8') as f:
    f.write(updated_content)

print("💾 Success! 'updated_resume.txt' tayyar ho gayi hai.")