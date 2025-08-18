import chromadb
chroma_client = chromadb.Client()
import chromadb.utils.embedding_functions as embedding_functions
import json
from typing import Tuple, List
from rank_bm25 import BM25Okapi # type: ignore

def setup_vector_database(documents, ids):

    chroma_client = chromadb.PersistentClient(path="./chroma_db")

    sentence_transformer_ef = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="sentence-transformers/distiluse-base-multilingual-cased-v2"
    )

    # switch `create_collection` to `get_or_create_collection` to avoid creating a new collection every time
    collection = chroma_client.get_or_create_collection(
        name="my_collection",
        embedding_function=sentence_transformer_ef, # type: ignore
        configuration={"hnsw": {"space": "cosine"}}  
    )

    collection.upsert(
        documents=documents,
        ids=ids
    )

    return collection

def setup_bm25_index(documents):
    tokenized_corpus = [doc.lower().split() for doc in documents]
    bm25 = BM25Okapi(tokenized_corpus)
    return bm25

def json_to_text_and_ids(json_file_path: str) -> Tuple[List[str], List[str]]:
    """
    Converts a JSON file containing student data into:
      1) a list of text strings (one per student)
      2) a list of student IDs
    """
    import json

    with open(json_file_path, "r", encoding="utf-8") as f:
        students = json.load(f)

    student_texts = []
    student_ids = []

    for student in students:
        text_parts = []

        # Basic info
        text_parts.append(f"Name: {student.get('name')}")
        text_parts.append(f"Age: {student.get('age')}")
        text_parts.append(f"College: {student.get('college')}")
        text_parts.append(f"Major: {student.get('major')}")
        text_parts.append(f"GPA: {student.get('gpa')}")
        text_parts.append(f"Graduation Year: {student.get('graduation_year')}")

        # Skills, career interests, industries
        if student.get("skills"):
            text_parts.append("Skills: " + ", ".join(student["skills"]))
        if student.get("career_interests"):
            text_parts.append("Career Interests: " + ", ".join(student["career_interests"]))
        if student.get("industries"):
            text_parts.append("Industry Interests: " + ", ".join(student["industries"]))

        # Projects
        if student.get("projects"):
            projects_text = []
            for project in student["projects"]:
                title = project.get("title")
                desc = project.get("description")
                techs = ", ".join(project.get("technologies", []))
                duration = project.get("duration")
                projects_text.append(f"{title}: {desc} Technologies: {techs}. Duration: {duration}.")
            text_parts.append("Projects: " + " ".join(projects_text))

        # Self Introduction
        if student.get("self_introduction"):
            text_parts.append("Self Introduction: " + student["self_introduction"])

        # Combine text and store ID
        student_texts.append("\n".join(text_parts))
        student_ids.append(str(student.get("id")))

    return student_texts, student_ids

#this is for the students_dataset.json file

# def json_to_text_and_ids(json_file_path: str) -> Tuple[List[str], List[str]]:
#     """
#     Converts a JSON file containing student data into:
#       1) a list of text strings (one per student)
#       2) a list of student IDs

#     Args:
#         json_file_path (str): Path to the JSON file.

#     Returns:
#         Tuple[List[str], List[str]]: (student_texts, student_ids)
#     """
#     with open(json_file_path, "r", encoding="utf-8") as f:
#         students = json.load(f)

#     student_texts = []
#     student_ids = []

#     for student in students:
#         text_parts = []

#         # Basic info
#         text_parts.append(f"Name: {student.get('name')}")
#         text_parts.append(f"Age: {student.get('age')}")
#         text_parts.append(f"College: {student.get('college')}")
#         text_parts.append(f"Major: {student.get('major')}")
#         text_parts.append(f"GPA: {student.get('gpa')}")
#         text_parts.append(f"Graduation Year: {student.get('graduation_year')}")

#         # Skills, career interests, industries
#         if student.get("skills"):
#             text_parts.append("Skills: " + ", ".join(student["skills"]))
#         if student.get("career_interests"):
#             text_parts.append("Career Interests: " + ", ".join(student["career_interests"]))
#         if student.get("industries"):
#             text_parts.append("Industries: " + ", ".join(student["industries"]))




#         # Projects
#         if student.get("projects"):
#             projects_text = []
#             for project in student["projects"]:
#                 title = project.get("title")
#                 desc = project.get("description")
#                 techs = ", ".join(project.get("technologies", []))
#                 duration = project.get("duration")
#                 projects_text.append(f"{title}: {desc} Technologies: {techs}. Duration: {duration}.")
#             text_parts.append("Projects: " + " ".join(projects_text))

#         # Courses
#         if student.get("courses"):
#             text_parts.append("Courses: " + ", ".join(student["courses"]))

        # Email and resume summary
        # if student.get("email"):
        #     text_parts.append(f"Email: {student['email']}")
        # if student.get("resume"):
        #     text_parts.append(f"Resume Summary: {student['resume']}")

        # Combine text and store ID
        # student_texts.append("\n".join(text_parts))
        # student_ids.append(str(student.get("id")))  # convert to string for ChromaDB

    # return student_texts, student_ids

def query_bm25(bm25, documents, query, top_k=5):
    tokenized_query = query.lower().split()
    scores = bm25.get_scores(tokenized_query)
    
    ranked = sorted(
        zip(range(len(documents)), documents, scores),
        key=lambda x: x[2],
        reverse=True
    )
    return ranked[:top_k]  # return top-k results

#this was used for only semantic search

# def query_collection(collection, query_texts):
#     results = collection.query(
#         query_texts=query_texts,  # Chroma will embed this for you
#         n_results=2
#     )
#     return results

#     # switch `add` to `upsert` to avoid adding the same documents every time

import numpy as np

def hybrid_search(collection, bm25, documents, ids, query, top_k=5, alpha=0.5):
    """
    alpha = weight for dense search (0.5 = equal weighting)
    """
    import numpy as np

    # --- Dense search ---
    dense_results = collection.query(query_texts=[query], n_results=top_k)
    dense_ids = dense_results["ids"][0]         # these are student IDs (from upsert)
    dense_scores = dense_results["distances"][0]  
    dense_scores = 1 - np.array(dense_scores)   # cosine distance -> similarity

    # --- Sparse search ---
    sparse_results = query_bm25(bm25, documents, query, top_k=top_k)
    sparse_ids = [ids[idx] for idx, _, _ in sparse_results]   # map BM25 index → student ID
    sparse_scores = np.array([score for _, _, score in sparse_results])

    # Normalize sparse scores
    if np.max(sparse_scores) > 0:
        sparse_scores = sparse_scores / np.max(sparse_scores)

    # --- Combine Scores ---
    hybrid_dict = {}
    for i, doc_id in enumerate(dense_ids):
        hybrid_dict[doc_id] = alpha * dense_scores[i]

    for i, doc_id in enumerate(sparse_ids):
        if doc_id in hybrid_dict:
            hybrid_dict[doc_id] += (1 - alpha) * sparse_scores[i]
        else:
            hybrid_dict[doc_id] = (1 - alpha) * sparse_scores[i]

    # Sort by combined score
    ranked = sorted(hybrid_dict.items(), key=lambda x: x[1], reverse=True)
    return ranked[:top_k]


# def run():
#     # Example usage:
#     texts, ids = json_to_text_and_ids("/Users/mohamad.alnajjar/Desktop/HowTelevision/Semantic-search-demo/students_dataset.json")
#     print(texts[0])  # first student's text
#     print(ids[0])    # first student's ID

#     collection = setup_vector_database(texts, ids)

#     # Example query
#     results = query_collection(collection, ["Students who have interest in finance and want to work in AI"])
#     print(results.get('ids', []))  # print IDs of results


def run():
    texts, ids = json_to_text_and_ids("students_dataset_refined.json")
    collection = setup_vector_database(texts, ids)
    
    bm25 = setup_bm25_index(texts)

    query = "Students with experience in AWS"
    hybrid_results = hybrid_search(collection, bm25, texts, ids, query, top_k=5, alpha=0.3)

    print("Hybrid results (student_id, score):")
    for student_id, score in hybrid_results:
        print(f"Student ID: {student_id}, Score: {score}")


# run()  # Comment out to prevent automatic execution when module is imported