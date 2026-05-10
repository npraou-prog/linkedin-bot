'''
Author:     Sai Vignesh Golla
LinkedIn:   https://www.linkedin.com/in/saivigneshgolla/

Copyright (C) 2024 Sai Vignesh Golla

License:    GNU Affero General Public License
            https://www.gnu.org/licenses/agpl-3.0.en.html
            
GitHub:     https://github.com/GodsScion/Auto_job_applier_linkedIn

Support me: https://github.com/sponsors/GodsScion

version:    26.01.20.5.08
'''


###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
default_resume_path = "all resumes/default/resume.pdf"      # (In Development)

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = "5"          # A number in quotes Eg: "0","1","2","3","4", etc.  (5+ years)

# Do you need visa sponsorship now or in future?
require_visa = "No"               # "Yes" or "No"

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = "https://nikprao.vercel.app"                           # "www.example.bio" or "" and so on....

# Please provide the link to your LinkedIn profile.
linkedIn = "https://linkedin.com/in/nikhil-p-rao"               # "https://www.linkedin.com/in/example" or "" and so on...

# What is the status of your citizenship? # If left empty as "", tool will not answer the question. However, note that some companies make it compulsory to be answered
# Valid options are: "U.S. Citizen/Permanent Resident", "Non-citizen allowed to work for any employer", "Non-citizen allowed to work for current employer", "Non-citizen seeking work authorization", "Canadian Citizen/Permanent Resident" or "Other"
us_citizenship = "Non-citizen allowed to work for any employer"



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = 100000           # 80000, 90000, 100000 or 120000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = 90000             # 800000, 900000, 1000000 or 1200000 and so on... Do NOT use quotes
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = 14                   # Any number >= 0 without quotes. Eg: 0, 7, 15, 30, 45, etc.
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Data Scientist | Machine Learning Enthusiast | Specializing in Predictive Modeling, AutoML APIs, Automation & Data Analysis" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
Data Scientist with 5+ years of experience delivering end-to-end data solutions across financial services and healthcare. Adept at building scalable ETL pipelines, real-time analytics platforms, and predictive models using Python, SQL, Airflow, Kafka, Snowflake, and Azure ML. Proven expertise in cloud-native data engineering (AWS, Azure, dbt), fraud detection, regulatory reporting, and self-service BI dashboards (Power BI, Tableau) that accelerate decision-making and improve operational efficiency. Skilled at collaborating with cross-functional teams to drive data governance, compliance (HIPAA, SOC 2, GDPR), and cost-optimized solutions that enhance client retention, risk management, and business growth.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Dear Hiring Manager,

I am writing to express my strong interest in a Data Scientist role at your organization. With over five years of hands-on experience building and deploying machine learning, NLP, and generative AI solutions across FinTech and Healthcare domains, I bring a proven ability to translate complex data into measurable business impact, from reducing analyst research time by 40% to improving patient outcome predictions by 40% over legacy systems.

My recent work at KatBotz has sharpened my expertise in production-grade AI engineering. I architected a RAG pipeline over 80+ Bloomberg financial metrics enabling natural language querying of complex documents, and built LLM-powered agents that continuously monitor financial ratios across 15+ companies, eliminating manual oversight while accelerating decision-making. I also designed automated report generation systems using prompt engineering and chain-of-thought reasoning, saving analysts approximately three hours per reporting cycle. Earlier, at Oracle Cerner, I developed predictive models for readmission risk and clinical anomaly detection, and engineered Airflow/PySpark ETL pipelines that reduced processing bottlenecks by 42% while maintaining full HIPAA compliance.

Technically, I am proficient in Python, PySpark, SQL, and frameworks including LangChain, HuggingFace Transformers, PyTorch, and Scikit-learn. I have built scalable data architectures on AWS, Azure, GCP, Snowflake, and Databricks, and I am experienced in the full MLOps lifecycle, from feature engineering and model development through deployment, monitoring, and governance. My research background at UMass Dartmouth (M.S. Data Science, GPA 3.9) further grounded me in applied NLP and generative AI, including fine-tuning transformer models and building vector-database-backed retrieval systems.

Beyond technical skills, I thrive in cross-functional environments where data science must connect directly with business goals. Whether collaborating with clinical teams to prioritize interventions, partnering with CX teams to reduce churn, or mentoring peers as Secretary of the Intelligent Modelling Club, I consistently focus on outcomes rather than outputs. I am eager to bring this same mindset to your team and contribute to solving your most challenging data problems.

I would welcome the opportunity to discuss how my experience and skills align with your needs. Thank you for your time and consideration, and I look forward to the possibility of contributing to your team.

Warm regards,
Nikhil Premachandra Rao
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Nikhil Premachandra Rao
Email: npraou@gmail.com
Phone: 7746368916
Location: Atlanta, GA 30519, United States
LinkedIn: https://linkedin.com/in/nikhil-p-rao
Portfolio: https://nikprao.vercel.app

Experience: 5+ years as a Data Scientist across financial services and healthcare industries.
Most Recent Employer: KatBotz

Skills: Python, SQL, Airflow, Kafka, Snowflake, Azure ML, AWS, Azure, dbt, Power BI, Tableau, scikit-learn, TensorFlow, PyTorch, Spark, Hadoop

Key Expertise: ETL pipelines, real-time analytics, predictive modeling, AutoML, fraud detection, regulatory reporting (HIPAA, SOC 2, GDPR), BI dashboards, data governance, cloud-native data engineering

Education: Masters level background in Data Science / Computer Science

Citizenship: Non-citizen allowed to work for any employer (no visa sponsorship needed)
Notice Period: 14 days
Desired Salary: $100,000
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = "KatBotz"        # "", "Lala Company", "Google", "Snowflake", "Databricks"

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = "8"             # Any number between "1" to "10" including 1 and 10, put it in quotes ""
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = False         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







############################################################################################################
'''
THANK YOU for using my tool 😊! Wishing you the best in your job hunt 🙌🏻!

Sharing is caring! If you found this tool helpful, please share it with your peers 🥺. Your support keeps this project alive.

Support my work on <PATREON_LINK>. Together, we can help more job seekers.

As an independent developer, I pour my heart and soul into creating tools like this, driven by the genuine desire to make a positive impact.

Your support, whether through donations big or small or simply spreading the word, means the world to me and helps keep this project alive and thriving.

Gratefully yours 🙏🏻,
Sai Vignesh Golla
'''
############################################################################################################