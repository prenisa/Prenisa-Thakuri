import os
from flask import Blueprint, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Define the Blueprint for the API
summarization_api = Blueprint('summarization_api', __name__)

# Get the OpenRouter API key from environment variables
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1"

# Initialize the LangChain model for summarization
llm = ChatOpenAI(
    model="mistralai/mistral-7b-instruct:free",
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_API_URL
)

# Create a prompt template for summarization
prompt_template = PromptTemplate.from_template(
    "Summarize the following text:\n\n---\n\n{text}\n\n---\n\nSummary:"
)

# Create a simple chain: prompt -> llm -> output parser
chain = prompt_template | llm | StrOutputParser()

@summarization_api.route('/summarize', methods=['POST'])
def summarize_text():
    """
    Summarizes text using the LangChain-powered API.
    """
    data = request.get_json()
    text = data.get('text')

    if not text:
        return jsonify({"error": "Text is required for summarization."}), 400

    try:
        # Invoke the LangChain chain with user input
        summary = chain.invoke({"text": text})
        return jsonify({"summary": summary})
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": "Failed to connect to the AI service. Please check your API key and network connection."}), 500
