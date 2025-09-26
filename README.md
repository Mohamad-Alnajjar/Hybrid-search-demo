# Hybrid Search Demo GG

A semantic search application that combines dense vector search with sparse BM25 search for finding relevant students from a dataset.

## Features

- **Hybrid Search**: Combines semantic (dense) and keyword-based (sparse) search
- **Interactive UI**: Streamlit-based web interface
- **Multilingual Support**: Uses multilingual sentence transformers
- **Adjustable Weighting**: Configure the balance between semantic and keyword search

## Technologies Used

- **ChromaDB**: Vector database for semantic search
- **BM25**: Sparse retrieval for keyword matching
- **Sentence Transformers**: For multilingual embeddings
- **Streamlit**: Web interface
- **Python**: Backend implementation

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd Semantic-search-demo
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the Streamlit application:
```bash
streamlit run streamlit.py
```

2. Open your browser and go to `http://localhost:8501`

3. Enter your search query and adjust the search parameters:
   - **Alpha**: Weight for semantic search (0.0 = pure BM25, 1.0 = pure semantic)
   - **Top K**: Number of results to return

## Files

- `streamlit.py`: Streamlit web interface
- `main.py`: Core search functionality and database setup
- `student_data_generator.py`: Script to generate synthetic student data
- `students_dataset_refined.json`: Sample dataset of student profiles
- `requirements.txt`: Python dependencies

## How It Works

1. **Data Processing**: Student profiles are converted to text representations
2. **Vector Database**: ChromaDB stores document embeddings for semantic search
3. **BM25 Index**: Creates sparse index for keyword matching
4. **Hybrid Scoring**: Combines scores from both methods using weighted average
5. **Results**: Returns top-k most relevant students with combined scores

## Search Examples

- "Students with experience in machine learning"
- "Finance background with Python skills"
- "自然言語処理に興味がある学生" (Japanese: Students interested in NLP)
