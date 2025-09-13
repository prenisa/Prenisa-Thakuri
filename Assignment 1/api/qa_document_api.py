import os
import io
import json
from flask import Blueprint, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from pypdf import PdfReader

# Load environment variables
load_dotenv()

# Define the Blueprint for the API
qa_document_api = Blueprint('qa_document_api', __name__)

# Get the OpenRouter API key from environment variables
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1"

# Initialize the LangChain model for Q&A
llm = ChatOpenAI(
    model="mistralai/mistral-7b-instruct:free",
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_API_URL
)

# Create a prompt template for the Q&A system
prompt_template = PromptTemplate.from_template(
    "You are a helpful assistant that answers questions based on a given document. "
    "Your response should be concise and directly answer the user's question. "
    "If the answer is not found in the document, state that you cannot find the answer.\n\n"
    "Document:\n\n---\n\n{document}\n\n---\n\nQuestion: {question}\n\nAnswer:"
)

# Create a simple chain: prompt -> llm -> output parser
chain = prompt_template | llm | StrOutputParser()

@qa_document_api.route('/qa', methods=['POST'])
def get_answer():
    """
    Answers a question based on a document using the LangChain-powered API.
    """
    # Check if a file was uploaded
    if 'file' not in request.files:
        return jsonify({"error": "No file part in the request."}), 400

    file = request.files['file']
    question = request.form.get('question')

    if not file.filename:
        return jsonify({"error": "No selected file."}), 400

    if not question:
        return jsonify({"error": "Question is required."}), 400

    # Read the file content
    document_content = ""
    try:
        # Check file extension
        if file.filename.endswith('.pdf'):
            pdf_reader = PdfReader(io.BytesIO(file.read()))
            for page in pdf_reader.pages:
                document_content += page.extract_text()
        else:
            # Read as a regular text file
            document_content = file.read().decode('utf-8')

    except Exception as e:
        print(f"Error reading file: {e}")
        return jsonify({"error": "Could not read the file. Please ensure it is a valid text or PDF file."}), 400

    try:
        # Invoke the LangChain chain with user input
        answer = chain.invoke({"document": document_content, "question": question})
        return jsonify({"answer": answer})
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": "Failed to connect to the AI service. Please check your API key and network connection."}), 500