import os
import json
from google import genai
from google.genai import types

# API Setup
API_KEY = os.environ.get("GEMINI_API_KEY")
if not API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable not set")
client = genai.Client(api_key=API_KEY)

def read_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        print(f"❌ Error: {file_path} file nahi mili!")
        return None

def run_structured_pipeline():
    print("🚀 Starting Path B: Structured JSON Data Pipeline...")
    
    resume_content = read_file('resume.txt')
    job_content = read_file('job.txt')
    
    if not resume_content or not job_content:
        return

    prompt = f"""
    Analyze the user's Resume against the Job Description.
    
    USER RESUME: {resume_content}
    TARGET JOB DESCRIPTION: {job_content}
    """
    
    print("🧠 Forcing Gemini to generate strict JSON structure...")
    
    try:
        # Naye SDK mein strict JSON schema enforce karne ka tareeqa
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config=types.GenerateContentConfig(
                # AI ko instructions config mein pass kar rahe hain
                system_instruction="You are a data extraction agent. You must output a JSON object containing match_score (int), keyword_gap (list of strings), and tailored_bullets (list of strings).",
                # Ye line sab se main hai: AI strictly JSON hi return karega
                response_mime_type="application/json"
            ),
        )
        
        # 1. Raw string response ko Python dictionary mein convert karna
        raw_json_text = response.text
        data_object = json.loads(raw_json_text)
        
        print("\n=================== STRUCTURED JSON OUTPUT ===================")
        # Python dictionary ko khoobsurat format (pretty print) mein dikhana
        print(json.dumps(data_object, indent=4))
        print("==============================================================")
        
        # 2. Backend validation check (Ab hum data ke components ko access kar sakte hain)
        print(f"\n🎯 Verified Score: {data_object['match_score']}%")
        print(f"⚠️ Total Missing Keywords: {len(data_object['keyword_gap'])}")
        
        # 3. JSON data ko local file mein dump/save karna
        with open('job_analysis_report.json', 'w', encoding='utf-8') as outfile:
            json.dump(data_object, outfile, indent=4)
        print("💾 File Saved: 'job_analysis_report.json' ban gayi hai!")

        print("✓ Pipeline successfully executed!")
        
    except Exception as e:
        print(f"❌ API Call or JSON parsing failed. Error: {e}")

if __name__ == "__main__":
    run_structured_pipeline()