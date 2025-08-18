import streamlit as st
from main import json_to_text_and_ids, setup_vector_database, setup_bm25_index, hybrid_search
import os

# Load data and set up DB + BM25 once
@st.cache_resource
def load_resources():
    try:
        #get the path from directory
        path = os.path.join(os.getcwd(), "students_dataset_refined.json")
        texts, ids = json_to_text_and_ids(path)
        
        with st.spinner("Setting up vector database..."):
            collection = setup_vector_database(texts, ids)
        
        with st.spinner("Setting up BM25 index..."):
            bm25 = setup_bm25_index(texts)
        
        return texts, ids, collection, bm25
    except Exception as e:
        st.error(f"Error loading resources: {e}")
        st.stop()

texts, ids, collection, bm25 = load_resources()

# Streamlit UI
st.title("🔍 Hybrid Student Search")

query = st.text_input("Enter your query:", "自然言語処理に興味がある学生")
alpha = st.slider("Weight for semantic search (alpha)", 0.0, 1.0, 0.7, 0.1)
top_k = st.number_input("Number of results", min_value=1, max_value=15, value=5)

if st.button("Search"):
    results = hybrid_search(collection, bm25, texts, ids, query, top_k=top_k, alpha=alpha)

    st.subheader("Results")
    for student_id, score in results:
        # find index of student_id in ids list
        idx = ids.index(student_id)
        student_profile = texts[idx]

        with st.expander(f"📘 Student ID: {student_id} | Score: {score:.4f}", expanded=True):
            st.text(student_profile)
