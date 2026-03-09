import string
import re
from collections import Counter
import math

# Preprocess the text

def preprocess_text(text):
    text = text.lower()  # Convert to lowercase
    text = text.translate(str.maketrans('', '', string.punctuation))  # Remove punctuation
    return text

# Extract keywords from the text

def extract_keywords(text):
    words = text.split()
    keywords = Counter(words)  # Count frequency of each word
    return keywords

# Calculate similarity score

def calculate_similarity(resume_keywords, job_keywords):
    common_keywords = resume_keywords & job_keywords  # Intersection of keywords
    total_keywords = resume_keywords | job_keywords  # Union of keywords
    if not total_keywords:
        return 0  # Avoid division by zero
    return len(common_keywords) / len(total_keywords) * 100  # Match percentage

# Analyze resume against job description

def analyze_resume(resume, job_description):
    resume_processed = preprocess_text(resume)
    job_processed = preprocess_text(job_description)
    resume_keywords = extract_keywords(resume_processed)
    job_keywords = extract_keywords(job_processed)

    # Calculate matching skills
    matching_skills = resume_keywords & job_keywords
    missing_skills = job_keywords - resume_keywords

    # Calculate match percentage
    match_percentage = calculate_similarity(resume_keywords.keys(), job_keywords.keys())

    # Generate recommendation message
    if match_percentage > 75:
        recommendation = "Strong match"
    elif match_percentage > 50:
        recommendation = "Moderate match"
    else:
        recommendation = "Weak match"

    return {
        'extracted_resume_keywords': list(resume_keywords.keys()),
        'extracted_job_keywords': list(job_keywords.keys()),
        'matching_skills': list(matching_skills),
        'missing_skills': list(missing_skills),
        'match_percentage': match_percentage,
        'recommendation': recommendation
    }

# Example usage (commented out)
# resume_text = "Your resume text here"
# job_description_text = "Job description text here"
# result = analyze_resume(resume_text, job_description_text)
# print(result)
