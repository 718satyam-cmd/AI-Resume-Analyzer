import re

def clean_text(text):
    """
    Cleans raw text by removing special characters, URLs, and extra whitespace.
    """
    if not text:
        return ""
        
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    # Remove emails
    text = re.sub(r'\S+@\S+', '', text)
    # Remove special characters and numbers (keeping only alphabets and spaces)
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    # Convert to lowercase
    text = text.lower()
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def extract_skills(text, predefined_skills=None):
    """
    Extracts potential skills from text using simple regex.
    """
    if not predefined_skills:
        # A basic list of IT/Software skills as a fallback
        predefined_skills = [
            'python', 'java', 'c++', 'sql', 'machine learning', 'data science',
            'react', 'node.js', 'aws', 'docker', 'kubernetes', 'tensorflow',
            'keras', 'pytorch', 'pandas', 'numpy', 'scikit-learn', 'nlp',
            'html', 'css', 'javascript', 'typescript', 'git', 'agile',
            'c#', 'ruby', 'php', 'swift', 'go', 'azure', 'gcp', 'spark', 'hadoop'
        ]
        
    cleaned = clean_text(text)
    
    found_skills = set()
    
    # 1. Match against predefined list
    for skill in predefined_skills:
        # Avoid partial matches (e.g. 'c' matching inside 'machine') by using word boundaries if possible
        # but skill names might contain special chars like C++ though the cleaned text won't have ++ 
        # Actually our clean_text removes '+', '#', etc. So 'c++', 'c#' won't match.
        # Let's adjust for cleaned text matching.
        
        # Clean the skill name the same way
        clean_skill = clean_text(skill)
        if not clean_skill:
            continue
            
        # Let's use word boundary matching
        pattern = r'\b' + re.escape(clean_skill) + r'\b'
        if re.search(pattern, cleaned):
            found_skills.add(skill) # add original skill name
                 
    return list(found_skills)
