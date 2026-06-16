import requests
from bs4 import BeautifulSoup

print("🕸️ Starting Web Scraper Test Layer...")

# 1. Fake Job Portal ka URL (Yeh sirf practice ke liye hai)
url = "https://realpython.github.io/fake-jobs/"

# 2. Website ka HTML data khincho
try:
    response = requests.get(url)
    # Status code 200 ka matlab hota hai "OK", yaani data mil gaya
    if response.status_code == 200:
        print("✅ Website content successfully fetched!")
    else:
        print(f"❌ Connection failed! Status Code: {response.status_code}")
        exit()
except Exception as e:
    print(f"❌ Error connecting to website: {e}")
    exit()

# 3. HTML ko Parse (Samajhna) karo
soup = BeautifulSoup(response.content, "html.parser")

# 4. Specific Job Elements dhoondo
# Is website par har job ka data ek div mein hai jiska id 'ResultsContainer' hai
results = soup.find(id="ResultsContainer")

# Us container ke andar saari job cards dhoondo (jo class 'card-content' mein hain)
job_elements = results.find_all("div", class_="card-content")

print(f"🎯 Total Jobs Found on Page: {len(job_elements)}\n")

# 5. Pehli 3 jobs ka data nikal kar print karo
for i, job_elem in enumerate(job_elements[:3], 1):
#     title_element = job_elem.find("h2", class_="title")
#     company_element = job_elem.find("h3", class_="company")
#     location_element = job_elem.find("p", class_="location")
    
#     # Text nikal kar fuzool ki khaali jagein saaf (.strip()) karo
#     title = title_element.text.strip()
#     company = company_element.text.strip()
#     location = location_element.text.strip()
    
#     print(f"--- Job #{i} ---")
#     print(f"💼 Role: {title}")
#     print(f"🏢 Company: {company}")
#     print(f"📍 Location: {location}\n")



# Pehli job (Senior Python Developer) ko target karte hain
    first_job = job_elements[0] if job_elements else None

if first_job:
    title = first_job.find("h2", class_="title").text.strip()
    company = first_job.find("h3", class_="company").text.strip()
    location = first_job.find("p", class_="location").text.strip()

# Hacking text for Job Description (Kyunki is website par description ke liye alag link hai, 
# hum seekhne ke liye ek generic string bana rahe hain jo job.txt mein jayegi)
job_description_content = f"""
Job Title: {title}
Company: {company}
Location: {location}

Requirements & Role:
We are looking for a {title}. The ideal candidate must have strong expertise in Python backend development. 
Must be proficient in Object-Oriented Programming (OOP), writing clean code, and working with APIs. 
Experience with AI tools, Prompt Engineering, and building automated pipelines is a huge plus.
"""

print("💾 Saving extracted job data directly into 'job.txt'...")

# data ko job.txt mein write (overwrite) karo
with open('job.txt', 'w', encoding='utf-8') as f:
    f.write(job_description_content.strip())

print("✨ Done! 'job.txt' has been updated with the latest scraped job.")