# XML Parsing in Python
import xml.etree.ElementTree as ET

# Parse XML string
xml_string = '''<?xml version="1.0"?>
<devices>
    <device>
        <name>Router1</name>
        <ip>192.168.1.1</ip>
    </device>
</devices>
'''

root = ET.fromstring(xml_string)

# Access elements
for device in root.findall('device'):
    name = device.find('name').text
    ip = device.find('ip').text
    print(f"{name}: {ip}")

# Parse XML file
tree = ET.parse('devices.xml')
root = tree.getroot()

# Access with XPath-like syntax
devices = root.findall('.//device')
for device in devices:
    print(device.attrib)  # Get attributes
