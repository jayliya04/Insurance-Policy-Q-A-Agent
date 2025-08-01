# Insurance Policy Q&A Agent

An Intelligent Chatbot application that helps users understand their insurance policies by answering questions based on the uploaded policy document. Built with Streamlit, LangChain, and Groq LLM.

## Features

- **PDF Upload**: Upload insurance policy PDFs directly through the web interface
- **AI-Powered Q&A**: Ask questions about your policy and get accurate answers
- **Context-Aware Responses**: Answers are based solely on the uploaded policy content
- **Source Citations**: View relevant excerpts from the policy that support each answer
- **Fast Processing**: Efficient text extraction and vector-based retrieval

## How It Works

1. **Document Processing**: The app extracts text from uploaded PDF insurance policies
2. **Text Chunking**: Large documents are split into manageable chunks for better processing
3. **Vector Embedding**: Text chunks are converted to vector embeddings using HuggingFace models
4. **Semantic Search**: When you ask a question, the system finds the most relevant policy sections
5. **AI Response**: Groq LLM generates accurate answers based on the retrieved context

## Installation

### Prerequisites

- Python 3.8 or higher
- Groq API key (get one at [https://console.groq.com/](https://console.groq.com/))

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd insurance-policy-qa-agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root and add your Groq API key:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

## Usage

1. **Upload Policy**: Click "Browse files" and select your insurance policy PDF
2. **Wait for Processing**: The app will extract and process your document (this may take a few moments)
3. **Ask Questions**: Type your questions about the policy in the text input field
4. **Review Answers**: Get detailed answers with supporting policy excerpts

### Example Questions

- "What is my deductible amount?"
- "What medical procedures are covered?"
- "What is the policy's effective date?"
- "Are prescription drugs covered?"
- "What is the claims process?"

## Technology Stack

- **Frontend**: Streamlit
- **LLM**: Groq (Llama 3.3 70B Versatile)
- **Vector Database**: Chroma
- **Embeddings**: HuggingFace (sentence-transformers/all-MiniLM-L6-v2)
- **PDF Processing**: PyPDF2
- **Text Processing**: LangChain

## Project Structure

```
Insurance-Policy-Q-A-Agent/
├── app.py              # Main Streamlit application
├── policy_rag.py       # RAG (Retrieval-Augmented Generation) functions
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .env               # Environment variables (create this)
```

## API Keys Required

- **Groq API Key**: Required for the LLM functionality
  - Sign up at [https://console.groq.com/](https://console.groq.com/)
  - Add your API key to the `.env` file

## Limitations

- Currently supports PDF format only
- Processing time depends on document size
- Answers are limited to information present in the uploaded policy
- Requires internet connection for API calls

## Disclaimer

This application is for informational purposes only. Always consult with your insurance provider or a qualified professional for official policy interpretations and decisions. 