# cs361_image_to_text_microservice

**A A description of what the microservice does**<br>
This microservice receives an image file (such as a photo of a clothing fabric label), extracts all readable text from it using Tesseract OCR, and returns the extracted text as a JSON list.

**B Clear instructions for how to programmatically REQUEST data from the microservice. Include an example call.**

The microservice must be running before making a request: 
python main.py

Send a POST request to the /image-to-text endpoint with the image attached as multipart/form-data under the key image.
```python
import requests:
with open('fabric_label.png', 'rb') as f:
    response = requests.post(
        'http://localhost:5001/image-to-text',
        files={ 'image': f }
    )
```

**C. Clear instructions for how to programmatically RECEIVE data from the microservice. Include an example call.**
The microservice always returns HTTP 200 with a JSON body containing a key fabrics whose value is a list of strings: one per line of text found in the image.
```json
data = response.json()
fabrics = data['fabrics']
print(fabrics)
```
output : ['Cotton 85%', 'Linen 10%', 'Silk 5%']

**D. UML sequence diagram showing how requesting and receiving data works. Make it detailed enough that your teammates (and your grader) will understand.**
![UML](UML.png)
