# JSON Parsing in Python
import json

# Parse JSON string to Python dictionary
json_string = '{"name": "Alice", "age": 25, "skills": ["Python", "APIs"]}'
data = json.loads(json_string)
print(data['name'])  # Output: Alice
print(data['skills'][0])  # Output: Python

# Parse JSON file
with open('data.json', 'r') as file:
    data = json.load(file)
print(data)
# Convert Python to JSON
python_dict = {"status": "success", "code": 200}
json_output = json.dumps(python_dict, indent=2)
print(json_output)