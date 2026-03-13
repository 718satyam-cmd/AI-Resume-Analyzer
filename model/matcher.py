from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.nlp_processor import clean_text

def calculate_similarity(resume_text, job_description):
    """
    Calculates the cosine similarity between a resume and a job description
    using TF-IDF vectorization.
    
    Args:
        resume_text (str): The extracted text from the resume.
        job_description (str): The provided job description text.
        
    Returns:
        float: Similarity score between 0.0 and 100.0.
    """
    
    # Clean both texts
    clean_resume = clean_text(resume_text)
    clean_jd = clean_text(job_description)
    
    if not clean_resume or not clean_jd:
        return 0.0
        
    # Combine texts for the vectorizer
    documents = [clean_resume, clean_jd]
    
    # Initialize TF-IDF Vectorizer
    # Using english stop words to ignore common words like 'the', 'is', 'a'
    vectorizer = TfidfVectorizer(stop_words='english')
    
    try:
        # Fit and transform the documents into TF-IDF matrix
        tfidf_matrix = vectorizer.fit_transform(documents)
        
        # Calculate cosine similarity between the two vectors (resume and JD)
        # tfidf_matrix[0] is resume, tfidf_matrix[1] is JD
        similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        
        # Convert to percentage
        return round(similarity * 100, 2)
        
    except Exception as e:
        print(f"Error calculating similarity: {e}")
        return 0.0
