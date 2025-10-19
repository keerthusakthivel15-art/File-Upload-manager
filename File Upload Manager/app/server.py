from flask import Flask, request, render_template_string
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_file():
    file = request.files['file']
    if file:
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        return 'File uploaded successfully!'
    return 'No file uploaded.'

# Optional: to serve HTML files for local testing
@app.route('/')
def home():
    return open('upload.html').read()

if __name__ == '__main__':
    app.run(debug=True)
