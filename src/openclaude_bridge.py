import subprocess
import json
import os

def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ Error: {file_path} nahi mili!")
        return None

def run_openclaude_pipeline():
    print("🚀 Starting OpenClaude Automated Automation Bridge...")
    
    # 1. Local files read karo
    resume_content = read_file('resume.txt')
    job_content = read_file('job.txt')
    
    if not resume_content or not job_content:
        return

    # 2. Strict Structured Prompt design karo
    # Strict Structured Prompt design karo
    prompt = f"""
You are a strict ATS backend parser. You must follow these rules blindly:
1. Output ONLY a valid raw JSON object.
2. Do NOT write any introduction like "Here is the JSON".
3. Do NOT include markdown blocks like ```json or ```.
4. Do NOT ask any follow up questions or make excuses.

Required JSON Structure:
{{
    "match_score": 85,
    "keyword_gap": ["Missing Skill 1", "Missing Skill 2"],
    "tailored_bullets": ["Upgraded Bullet 1", "Upgraded Bullet 2"]
}}

RESUME TO ANALYZE:
{resume_content}

JOB DESCRIPTION TO MATCH:
{job_content}
"""

    print("🤖 Sending data to OpenClaude via Subprocess Pipeline...")

    try:
        # 3. Python background mein openclaude command chalaye ga
        # --model gemini-2.5-flash hum sath bhej rahe hain taake free model hi chale
        # Hum ne '--model' wala lafda khatam kar diya, kyunki OpenClaude ab internal settings use karega
        process = subprocess.run(
            ['openclaude'],
            input=prompt,                # Prompt automatic chala jayega
            capture_output=True,         
            text=True,                   
            encoding='utf-8',
            shell=True                   
        )

        raw_output = process.stdout.strip()
        
        # 4. JSON Validation and Saving
        # Check karte hain ke jo return aaya wo valid JSON hai ya nahi
        data_object = json.loads(raw_output)
        
        with open('job_analysis_report.json', 'w', encoding='utf-8') as outfile:
            json.dump(data_object, outfile, indent=4)
            
        print("💾 Success! OpenClaude response saved to 'job_analysis_report.json'")
        print(f"🎯 Match Score: {data_object.get('match_score')}%")

    except json.JSONDecodeError:
        print("❌ Error: OpenClaude ne clean JSON return nahi kiya. Output yeh tha:")
        print(raw_output)
    except Exception as e:
        print(f"❌ Pipeline failed. Error: {e}")

if __name__ == "__main__":
    run_openclaude_pipeline()