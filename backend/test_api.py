import requests

url = 'http://127.0.0.1:5000/evaluate'
data = {
    'name': 'Alice',
    'id': '001',
    'summary': 'This is a summary.'
}
files = {
    'file': open('sample.txt', 'rb')  # Make sure sample.txt exists in your folder
}

response = requests.post(url, data=data, files=files)
print(response.json())
