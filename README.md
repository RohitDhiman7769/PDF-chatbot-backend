# PDF Chatbot Backend

A RAG (Retrieval-Augmented Generation) based chatbot that allows users to upload PDF documents and ask questions about their content using Google's Gemini AI and Pinecone Vector Database.

## 🚀 Tech Stack

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High-performance web framework for building APIs.
- **LLM**: [Google Gemini 1.5 Flash](https://ai.google.dev/) - For generating natural language answers.
- **Vector Database**: [Pinecone](https://www.pinecone.io/) - For efficient semantic search and retrieval.
- **Embeddings**: [Sentence-Transformers](https://www.sbert.net/) (`all-MiniLM-L6-v2`) - To convert text into numerical vectors.
- **PDF Processing**: [PyPDF](https://pypdf.readthedocs.io/) - For extracting text from PDF files.
- **Language**: Python 3.10+

## 🛠️ Installation & Setup

1. **Clone the repository** (if applicable).
2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure Environment Variables**:
   Create a `.env` file in the root directory and add your API keys:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   PINECONE_API_KEY=your_pinecone_api_key_here
   ```

## 📂 Project Structure & File Descriptions

### **Root**
| File | Description |
| :--- | :--- |
| `main.py` | Initialises FastAPI app, handles CORS, and includes routers. |
| `requirements.txt` | List of all Python packages required for the project. |
| `.env` | Stores sensitive environment variables (API keys). |

### **`/routers` (API Endpoints)**
| File | Description |
| :--- | :--- |
| `upload.py` | Endpoint `POST /upload`: Handles PDF upload, text extraction, splitting, and vector storage. |
| `questions.py` | Endpoint `POST /asked_question`: Receives user queries, retrieves context, and returns AI answers. |

### **`/services` (Business Logic)**
| File | Description |
| :--- | :--- |
| `pdf_reader.py` | Extracts raw text from uploaded PDF files. |
| `text_splitter.py` | Splits long extracted text into manageable chunks. |
| `embeddings.py` | Uses `SentenceTransformer` to generate vector embeddings for text chunks. |
| `retrieval.py` | Handles semantic search using Pinecone to find relevant chunks for a user's question. |
| `llm.py` | Formats context and questions into prompts for the Google Gemini model. |

### **`/vector_db`**
| File | Description |
| :--- | :--- |
| `db.py` | Manages connection to Pinecone, index creation, and upserting vectors. |

---

## 🏎️ Running the Project

Run the development server using Uvicorn:
```bash
python -m uvicorn main:app --reload
```
The API will be available at `http://localhost:8000`. You can view the interactive documentation at `http://localhost:8000/docs`.
