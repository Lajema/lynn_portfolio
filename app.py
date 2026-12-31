from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    client_data = {
        "name": "Lynn Ajema",
        "title": "Data Scientist & MEL Officer",
        "socials": {
            "linkedin": "https://www.linkedin.com/in/lynn-ajema-msc-8331ba197/",
            "github": "https://github.com/Lajema"
        },
        "skills": [
            "Data Analysis & Science", 
            "Monitoring, Evaluation & Learning (MEL)",
            "Machine Learning", 
            "Python, R, SQL & Stata", 
            "Statistical Modeling", 
            "Agile Project Management", 
            "Data Visualization"
        ],
        # Each project shows the image at static/<image>. Just drop the file in static/images/.
        "projects": [
            {
                "title": "Credit Risk Prediction", 
                "tag": "Python / Flask / React",
                "image": "images/credit(1).png",
                "url": "https://docs.google.com/document/d/1xX-BciZB3zXn5hAx5Wj7Kt-jDRA-0iXt/edit#heading=h.sbx6azq02tzr"
            },
            {
                "title": "Churn Prediction", 
                "tag": "Data Science / Machine Learning",
                "image": "images/churn.png",
                "url": "https://github.com/Lajema/churn_prediction"
            },
            {
                "title": "KPMDC Healthcare Dashboard", 
                "tag": "Data Analysis / Data Visualization",
                "image": "images/healthcare.png",
                "url": "https://lajema-health-kmpdc-app-np0yvy.streamlit.app/"
            },
            {
                "title": "Kenya Economic Story", 
                "tag": "Python / Economics",
                "image": "images/kenya_economic_story.png",
                "url": "https://github.com/Lajema/Kenya-economic-story"
            },
            {
                "title": "Marketing A/B Testing", 
                "tag": "Python / Statsmodels",
                "image": "images/ab_testing.png",
                "url": "https://github.com/Lajema/Marketing-AB-Testing"
            },
            {
                "title": "Kenya Green Horizon Storyboard", 
                "tag": "Data Analytics",
                "image": "images/green_horizon.png",
                "url": "https://github.com/Lajema/kenya_green_horizon_storyboard"
            }
        ],
        "timeline": [
            {
                "year": "July 2022 - Present", 
                "role": "Data Analyst", 
                "company": "L-IFT", 
                "details": "Conducting core data analysis, streamlining field data collection pipelines, and contributing to project monitoring."
            },
            {
                "year": "September 2022 - Present", 
                "role": "Freelance Data Analyst", 
                "company": "Aesops Ke", 
                "details": "Providing custom analytics solutions, statistical modeling, and data reporting for diverse clients."
            },
            {
                "year": "July 2021 - July 2022", 
                "role": "Client Relations Officer", 
                "company": "DTE Consultancy", 
                "details": "Managed client engagements, gathering key operational feedback and supporting client success initiatives."
            }
        ],
        "education": [
            {
                "degree": "Master's Degree in Data Science", 
                "school": "KCA University", 
                "year": "Sep 2024 – Nov 2026"
            },
            {
                "degree": "Bachelor's Degree in Statistics", 
                "school": "Taita Taveta University", 
                "year": "August 2016 - May 2021"
            },
            {
                "degree": "Certification: Agile Project Management", 
                "school": "HP LIFE", 
                "year": "Apr 2026 – May 2026"
            }
        ]
    }
    return render_template('index.html', data=client_data)

if __name__ == '__main__':
    app.run(debug=True)
