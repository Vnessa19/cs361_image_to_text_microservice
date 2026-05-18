from flask import Flask, request, jsonify
from flask_cors import CORS
import pytesseract
from PIL import Image
import io

app = Flask(__name__)
CORS(app)

@app.route('/image-to-text', methods=['POST'])
def image_to_text():
    # check if a file was actually sent
    if 'image' not in request.files:
        return jsonify({ 'fabrics': [] })

    file = request.files['image']

    # check if the file is empty
    if file.filename == '':
        return jsonify({ 'fabrics': [] })

    try:
        # open image and run tesseract
        image = Image.open(io.BytesIO(file.read()))
        text = pytesseract.image_to_string(image)

        # if nothing was read (blank page)
        if not text.strip():
            return jsonify({ 'fabrics': [] })

        # split into lines, remove empty lines
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        return jsonify({ 'fabrics': lines })

    except Exception as e:
        return jsonify({ 'fabrics': [], 'error': str(e) })


if __name__ == '__main__':
    app.run(port=5001, debug=True)