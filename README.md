# AI-Powered Knowledge Search System for Enterprise Documents using RAG

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.39.0-FF4B4B.svg)
![OpenSearch](https://img.shields.io/badge/OpenSearch-2.11.0-005EB8.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**A privacy-focused, enterprise-grade RAG system for intelligent document search and Q&A**

[Features](#features) • [Architecture](#architecture) • [Installation](#installation) • [Usage](#usage) • [Documentation](#documentation)

</div>

---

## 🎯 Overview

An AI-powered knowledge search system that enables semantic search and natural language querying across enterprise document repositories. Built with Retrieval-Augmented Generation (RAG) architecture, this system combines traditional keyword search with advanced vector similarity to deliver accurate, context-aware responses—all running locally for maximum data privacy.

### Key Highlights

- 🔒 **100% Local & Private** - All processing happens on your machine, no data leaves your infrastructure
- 🔍 **Hybrid Search** - Combines BM25 keyword matching with FAISS vector similarity for superior accuracy
- 🤖 **AI-Powered Q&A** - Natural language interface powered by local LLMs (Ollama)
- 📄 **PDF Processing** - Automatic text extraction with OCR fallback for scanned documents
- ⚡ **Real-time Streaming** - Live response generation for better user experience
- 🎨 **Modern UI** - Clean, professional dark-themed interface built with Streamlit

---

## ✨ Features

### Document Management
- **Multi-format Support**: PDF documents with automatic text extraction
- **Intelligent Chunking**: Overlapping text chunks (300 chars, 100 overlap) for context preservation
- **Batch Upload**: Process multiple documents simultaneously
- **Document Lifecycle**: Easy upload, view, and delete operations

### Search & Retrieval
- **Hybrid Search Engine**: Combines lexical (BM25) and semantic (vector) search
- **Vector Embeddings**: 768-dimensional embeddings using Sentence Transformers (all-mpnet-base-v2)
- **FAISS Integration**: High-performance approximate nearest neighbor search
- **Score Normalization**: Min-max normalization with arithmetic mean for optimal ranking

### AI Chat Interface
- **RAG Mode**: Context-aware responses grounded in your documents
- **Chat Mode**: General knowledge Q&A without document context
- **Conversation History**: Maintains context across multiple turns
- **Streaming Responses**: Real-time token-by-token generation
- **Configurable Parameters**: Adjustable temperature and result count

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Streamlit Web UI                         │
│  ┌──────────┐  ┌────────────┐  ┌──────────────────┐       │
│  │ Welcome  │  │  Chatbot   │  │ Upload Documents │       │
│  └──────────┘  └─────┬──────┘  └────────┬─────────┘       │
└────────────────────────┼──────────────────┼─────────────────┘
                         │                  │
         ┌───────────────┴──────┐          │
         │                      │          │
         ▼                      ▼          ▼
┌─────────────────┐    ┌──────────────────────┐
│   Chat Engine   │    │  Ingestion Pipeline  │
│                 │    │                      │
│ • Prompt Build  │    │ • PDF Extraction     │
│ • LLM Interface │    │ • Text Chunking      │
│ • Streaming     │    │ • Embedding Gen      │
└────────┬────────┘    │ • Bulk Indexing      │
         │             └──────────┬───────────┘
         │                        │
         ▼                        ▼
┌──────────────────┐    ┌──────────────────┐
│  Hybrid Search   │◄───┤   Embeddings     │
│                  │    │                  │
│ • BM25 + KNN     │    │ • SentenceTransf │
│ • FAISS Engine   │    │ • 768-dim vectors│
└────────┬─────────┘    └──────────────────┘
         │
         ▼
┌─────────────────────────────────────────┐
│         External Services               │
│  ┌──────────────┐  ┌─────────────────┐ │
│  │  OpenSearch  │  │  Ollama LLM     │ │
│  │  (localhost) │  │  (llama3.2:1b)  │ │
│  └──────────────┘  └─────────────────┘ │
└─────────────────────────────────────────┘
```

### Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Frontend** | Streamlit 1.39.0 | Web interface |
| **Search Engine** | OpenSearch 2.11.0 | Hybrid search with FAISS |
| **Embeddings** | Sentence Transformers 3.1.1 | Text vectorization |
| **LLM** | Ollama (llama3.2:1b) | Local language model |
| **ML Framework** | PyTorch 2.4.1 | Deep learning backend |
| **PDF Processing** | PyPDF2 3.0.1 | Document extraction |
| **OCR** | pytesseract 0.3.13 | Scanned document support |

---

## 🚀 Installation

### Prerequisites

- **Python**: 3.11 or higher
- **OpenSearch**: 2.11.0 or higher (running on localhost:9200)
- **Ollama**: Latest version with llama3.2:1b model
- **System**: macOS, Linux, or Windows with WSL

### Step 1: Clone the Repository

```bash
git clone https://github.com/dheerajsajja/ai-knowledge-search-rag.git
cd ai-knowledge-search-rag
```

### Step 2: Set Up Python Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Install OpenSearch

**Using Docker (Recommended)**:
```bash
docker pull opensearchproject/opensearch:2.11.0
docker run -d -p 9200:9200 -p 9600:9600 \
  -e "discovery.type=single-node" \
  -e "plugins.security.disabled=true" \
  opensearchproject/opensearch:2.11.0
```

**Verify OpenSearch**:
```bash
curl http://localhost:9200
```

### Step 4: Install Ollama and Pull Model

```bash
# Install Ollama (visit https://ollama.ai for platform-specific instructions)

# Pull the LLM model
ollama pull llama3.2:1b
```

### Step 5: Configure Search Pipeline

```bash
curl -X PUT "localhost:9200/_search/pipeline/nlp-search-pipeline" \
  -H 'Content-Type: application/json' -d'
{
  "description": "Post processor for hybrid search",
  "phase_results_processors": [
    {
      "normalization-processor": {
        "normalization": {"technique": "min_max"},
        "combination": {
          "technique": "arithmetic_mean",
          "parameters": {"weights": [0.3, 0.7]}
        }
      }
    }
  ]
}'
```

---

## 💻 Usage

### Starting the Application

```bash
# Ensure you're in the project directory
cd ai-knowledge-search-rag

# Deactivate conda if active (important!)
conda deactivate

# Activate virtual environment
source .venv/bin/activate

# Run the application
streamlit run Welcome.py
```

The application will open in your browser at `http://localhost:8501`.

### Uploading Documents

1. Navigate to **📄 Upload Documents** in the sidebar
2. Click **Browse files** and select PDF documents
3. Wait for processing (extraction → chunking → embedding → indexing)
4. View uploaded documents in the list below

### Chatting with Documents

1. Navigate to **🤖 Chatbot** in the sidebar
2. **Enable RAG mode** to search your documents
3. Adjust settings:
   - **Number of Results**: How many document chunks to retrieve (1-10)
   - **Temperature**: Response creativity (0.0 = focused, 1.0 = creative)
4. Type your question and press Enter
5. Watch the AI generate a response in real-time

### Configuration

Edit `src/constants.py` to customize:

```python
EMBEDDING_MODEL_PATH = "sentence-transformers/all-mpnet-base-v2"
OLLAMA_MODEL_NAME = "llama3.2:1b"  # Change to larger model for better quality
TEXT_CHUNK_SIZE = 300  # Adjust chunk size
EMBEDDING_DIMENSION = 768  # Must match embedding model
```

---

## 📚 Documentation

### Project Structure

```
ai-knowledge-search-rag/
├── Welcome.py                 # Main entry point
├── pages/
│   ├── 1_🤖_Chatbot.py       # Chat interface
│   └── 2_📄_Upload_Documents.py  # Document management
├── src/
│   ├── chat.py               # LLM integration
│   ├── opensearch.py         # Hybrid search
│   ├── embeddings.py         # Vector generation
│   ├── ingestion.py          # Document indexing
│   ├── utils.py              # Text processing
│   ├── constants.py          # Configuration
│   └── index_config.json     # OpenSearch schema
├── requirements.txt          # Python dependencies
├── START_APP.md             # Startup guide
└── README.md                # This file
```

### How It Works

**Document Upload Flow**:
1. PDF uploaded → Text extracted (PyPDF2)
2. Text cleaned and chunked (300 chars, 100 overlap)
3. Chunks converted to 768-dim vectors (Sentence Transformers)
4. Vectors + text indexed in OpenSearch

**Query Flow (RAG Mode)**:
1. User query → Embedded to 768-dim vector
2. Hybrid search: BM25 (text) + FAISS (vector)
3. Top-K results retrieved and ranked
4. Results injected into LLM prompt as context
5. Ollama generates streaming response

---

## 🔧 Troubleshooting

### NumPy Compatibility Error

If you see `ImportError: numpy.core.multiarray failed to import`:

```bash
pip install numpy==1.26.4
```

This is due to PyTorch 2.4.1 incompatibility with NumPy 2.x.

### OpenSearch Connection Refused

Ensure OpenSearch is running:
```bash
curl http://localhost:9200
```

If not running, start the Docker container or service.

### Ollama Model Not Found

Pull the required model:
```bash
ollama pull llama3.2:1b
```

### Virtual Environment Issues

Always deactivate conda before activating venv:
```bash
conda deactivate
source .venv/bin/activate
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **OpenSearch** for the powerful search engine
- **Ollama** for local LLM inference
- **Sentence Transformers** for high-quality embeddings
- **Streamlit** for the amazing web framework

---

## 📧 Contact

**Dheeraj Sajja**

- GitHub: [@dheerajsajja](https://github.com/dheerajsajja)
- Project Link: [https://github.com/dheerajsajja/ai-knowledge-search-rag](https://github.com/dheerajsajja/ai-knowledge-search-rag)

---

<div align="center">

**Built with ❤️ for Enterprise Knowledge Management**

⭐ Star this repo if you find it useful!

</div>
