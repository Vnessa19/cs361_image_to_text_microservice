import requests

BASE_URL = 'http://localhost:5001/image-to-text'

def test_with_image(filepath):
    print(f'\nTesting with: {filepath}')
    with open(filepath, 'rb') as f:
        response = requests.post(BASE_URL, files={ 'image': f })
    print(f'Status code: {response.status_code}')
    print(f'Response: {response.json()}')

def test_no_file():
    print('\nTesting with no file sent:')
    response = requests.post(BASE_URL)
    print(f'Status code: {response.status_code}')
    print(f'Response: {response.json()}')


if __name__ == '__main__':
    test_with_image('test_images/natural.png')
    test_with_image('test_images/synthetic.png')  
    test_with_image('test_images/blank.png')
    test_no_file()