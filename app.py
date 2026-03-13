import streamlit as st
import pandas as pd
from utils.pdf_extractor import extract_text_from_pdf
from utils.nlp_processor import extract_skills
from model.matcher import calculate_similarity

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""
    <style>
    .stApp {
        background-color: #f7f9fa;
    }
    .main-header {
        font-size: 40px;
        font-weight: 700;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 20px;
    }
    .sub-header {
        font-size: 20px;
        color: #4B5563;
        text-align: center;
        margin-bottom: 40px;
    }
    .card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    .metric-value {
        font-size: 36px;
        font-weight: 800;
        color: #2563EB;
    }
    .skill-tag {
        display: inline-block;
        padding: 5px 12px;
        margin: 4px;
        border-radius: 20px;
        background-color: #E0E7FF;
        color: #3730A3;
        font-weight: 500;
        font-size: 14px;
    }
    </style>
""", unsafe_allow_html=True)


def main():
    st.markdown('<p class="main-header">🤖 AI Resume Analyzer</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Upload resumes and compare them against Job Descriptions using AI</p>', unsafe_allow_html=True)

    # Layout: Two columns
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("1. Paste Job Description")
        job_description = st.text_area(
            "Enter the Job Description here:",
            height=250,
            placeholder="e.g., We are looking for a Software Engineer with 3+ years of experience in Python, AWS..."
        )
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("2. Upload Resumes")
        uploaded_files = st.file_uploader(
            "Choose PDF resumes",
            type="pdf",
            accept_multiple_files=True
        )
        st.markdown('</div>', unsafe_allow_html=True)
        
        analyze_button = st.button("Run Analysis 🚀", type="primary", use_container_width=True)


    if analyze_button:
        if not job_description:
            st.warning("⚠️ Please enter a Job Description.")
        elif not uploaded_files:
            st.warning("⚠️ Please upload at least one Resume.")
        else:
            with st.spinner("Analyzing Resumes..."):
                results = []
                
                # Process each uploaded resume
                for file in uploaded_files:
                    # 1. Extract text from PDF
                    resume_text = extract_text_from_pdf(file)
                    
                    if not resume_text:
                        st.error(f"Could not extract text from {file.name}. Skipping.")
                        continue
                        
                    # 2. Extract Skills
                    skills = extract_skills(resume_text)
                    
                    # 3. Calculate Similarity Score
                    match_score = calculate_similarity(resume_text, job_description)
                    
                    results.append({
                        "File Name": file.name,
                        "Match Score (%)": match_score,
                        "Detected Skills": skills,
                        "Raw Text": resume_text
                    })
                
                # Display Results
                if results:
                    st.divider()
                    st.subheader("📊 Analysis Results")
                    
                    # Sort results by match score descending
                    results.sort(key=lambda x: x["Match Score (%)"], reverse=True)
                    
                    # Display top result overview
                    top_candidate = results[0]
                    st.success(f"🏆 Top Match: **{top_candidate['File Name']}** with a score of **{top_candidate['Match Score (%)']}%**")
                    
                    # Display detailed results for each resume
                    for idx, result in enumerate(results):
                        with st.expander(f"#{idx+1} candidate: {result['File Name']} - Score: {result['Match Score (%)']}%"):
                            st.write("**Detected Skills:**")
                            skills_html = "".join([f'<span class="skill-tag">{s}</span>' for s in result['Detected Skills']])
                            if not skills_html:
                                skills_html = "<p>No predefined skills found.</p>"
                            st.markdown(f'<div style="padding:10px 0;">{skills_html}</div>', unsafe_allow_html=True)
                            
                            st.write("**Resume Snippet (First 500 chars):**")
                            snippet = result['Raw Text'][:500] + "..." if len(result['Raw Text']) > 500 else result['Raw Text']
                            st.info(snippet)

if __name__ == "__main__":
    main()
