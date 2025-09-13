# AI Microservices with Flask and LangChain

This project is a simple web application that demonstrates three different AI microservices:
* **Text Summarization:** Summarizes a provided text using an AI model.
* **Document Q&A:** Answers questions based on a provided PDF or TXT document.
* **Learning Path Generation:** Creates a step-by-step learning path for a given topic and skill level.

The backend is built with Python using the **Flask** framework, and the AI functionality is powered by the **LangChain** framework, which is connected to the **OpenRouter** API. The frontend is a simple, responsive UI built with vanilla HTML, CSS (using Tailwind CSS), and JavaScript.

## Features

* **Modular Architecture:** The project is structured with separate Python modules for each microservice, making it easy to add or remove features.
* **AI Integration:** Leverages the LangChain framework to interact with powerful Large Language Models (LLMs) via the OpenRouter API.
* **User-Friendly Interface:** A clean and modern UI for each service, with a central homepage for navigation.
* **File Uploads:** Supports uploading `.txt` and `.pdf` files for the Q&A service.

## Getting Started

Follow these steps to get the project up and running on your local machine.

### Prerequisites

* **Python 3.8+**: Ensure Python is installed on your system.
* **OpenRouter API Key**: You'll need to sign up for a free OpenRouter account and generate an API key.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd AI-Microservices-Python
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # On Windows
    venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    * Create a file named `.env` in the root of your project directory.
    * Add your OpenRouter API key to this file:
    ```
    OPENROUTER_API_KEY="your_openrouter_api_key_here"
    ```

### Usage

1.  **Run the Flask application:**
    ```bash
    python app.py
    ```
2.  Open your web browser and navigate to `http://127.0.0.1:5000`.

You will see the home page, where you can navigate to each of the three AI-powered microservices.

---