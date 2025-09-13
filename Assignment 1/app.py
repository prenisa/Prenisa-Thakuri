from flask import Flask, render_template
from api.summarization_api import summarization_api
from api.qa_document_api import qa_document_api
from api.learning_path_api import learning_path_api

app = Flask(__name__, template_folder='public')

# Register the blueprints for the different microservices
app.register_blueprint(summarization_api, url_prefix='/api')
app.register_blueprint(qa_document_api, url_prefix='/api')
app.register_blueprint(learning_path_api, url_prefix='/api')

@app.route('/')
def home():
    """Renders the home page of the application."""
    return render_template('home.html')

@app.route('/summarize.html')
def summarize_page():
    """Renders the summarization page."""
    return render_template('summarize.html')

@app.route('/qa.html')
def qa_page():
    """Renders the Q&A page."""
    return render_template('qa.html')

@app.route('/learning-path.html')
def learning_path_page():
    """Renders the learning path page."""
    return render_template('learning-path.html')

if __name__ == '__main__':
    app.run(debug=True)
