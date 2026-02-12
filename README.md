# chat bot 

# https://streamlit.io

# LangChain for orchestration

# docker pull ollama/ollama:rocm

# mongodb for storing data

# How a RAG Application Works 

# Input Query: A user submits a question (e.g., “What’s our PTO policy for remote workers hired after 2023?”). 

# Embedding & Retrieval: The query is converted into a vector using an embedding model. This vector is used to search a vector database for semantically similar documents or data. 

# Context Augmentation: Relevant documents (e.g., HR policies, internal knowledge bases) are retrieved and added to the original prompt as context. 

# Generation: The LLM generates a response based on both the augmented prompt and its internal knowledge, producing a more accurate, fact-based answer.


- PDF Processing - Extract and chunk text 
- Embedding Generation - Convert text to vectors 
- Elasticsearch

- Vector Database - Store and retrieve embeddings - vectorDB 

- LLM Integration - Generate answers from retrieved context - ollama

- Chat Interface - User interaction layer - streamlit


# workflow

### Data Ingestion Pipeline:
- pdfs,files
- chunking
- embedding
- chromaDB

### similarity search in chromaDB

# Setup Instructions:
1. Clone the Repository: git clone <repository_url>
2. Install Dependencies: pip install -r requirements.txt
3. Configure Environment Variables: Set up necessary API keys and database connections.
4. Run the Application: streamlit run app.py
5. Access the Chat Interface: Open your web browser and navigate to http://localhost:8501
# Usage Instructions:
1. Upload Documents: Use the interface to upload PDFs or other documents.
2. Ask Questions: Enter your queries in the chat interface.
3. View Responses: The system will retrieve relevant information and generate answers.
4. Review Conversation History: (If implemented) Check past interactions for context.
# Contribution Guidelines:
1. Fork the Repository: Create your own copy of the project.
2. Create a Branch: Use a descriptive name for your feature or bug fix.
3. Make Changes: Implement your feature or fix the bug.
4. Test Thoroughly: Ensure your changes work as expected.       
5. Submit a Pull Request: Describe your changes and submit for review.
# License:
This project is licensed under the MIT License. See the LICENSE file for details.
# Contact Information:
For questions or support, please contact [Your Name] at [Your Email Address].







