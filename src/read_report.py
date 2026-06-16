import json

# Jo file abhi bani hai, usey read karo
with open('job_analysis_report.json', 'r') as file:
    report_data = json.load(file)

print("--- AI Gaps Analysis ---")
# TODO: missing keywords ko loop ke zariye ek ek karke print karo
for keyword in report_data['keyword_gap']:
    print(f"- Missing: {keyword}")