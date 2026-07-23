# YAML Parsing in Python
import yaml

# Parse YAML string
yaml_string = '''
server:
  host: localhost
  port: 8080
  databases:
    - name: users_db
      type: postgresql
    - name: cache_db
      type: redis
'''

data = yaml.safe_load(yaml_string)
print(data['server']['host'])  # Output: localhost
print(data['server']['databases'][0]['name'])  # Output: users_db

# Parse YAML file
with open('config.yaml', 'r') as file:
    config = yaml.safe_load(file)

# Convert Python to YAML
python_dict = {
    'version': '1.0',
    'services': ['web', 'api', 'database']
}
yaml_output = yaml.dump(python_dict, default_flow_style=False)
print(yaml_output)