import os
from flask import Blueprint, request, jsonify
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Define the Blueprint for the API
learning_path_api = Blueprint('learning_path_api', __name__)

# Get the OpenRouter API key from environment variables
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_API_URL = "https://openrouter.ai/api/v1"

# Initialize the LangChain model with OpenRouter
llm = ChatOpenAI(
    model="mistralai/mistral-7b-instruct:free", 
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_API_URL
)

# Create a prompt template to guide the LLM's response to generate structured Markdown
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are an expert educator. Create a detailed learning path for the user. Your response MUST be in Markdown format, with each major step as a heading and subtopics as a bulleted list."),
    ("human", "Create a learning path for a {skill_level} on the topic of '{topic}'.")
])

# Use a simple string parser
chain = prompt_template | llm | StrOutputParser()

@learning_path_api.route('/learning-path', methods=['POST'])
def generate_learning_path():
    """
    Generates a structured learning path using the LangChain-powered API.
    """
    data = request.get_json()
    topic = data.get('topic')
    skill_level = data.get('skill_level')

    if not topic or not skill_level:
        return jsonify({"error": "Topic and skill_level are required."}), 400

    try:
        # Invoke the LangChain chain, which returns a Markdown string
        markdown_text = chain.invoke({
            "topic": topic, 
            "skill_level": skill_level
        })
        
        # The API will now return the raw Markdown text
        return jsonify({"path": markdown_text})
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": "An unexpected error occurred. Please check your API key and network connection."}), 500