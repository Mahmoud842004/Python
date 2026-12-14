import urllib.request
import urllib.parse
import json

serviceurl = 'https://py4e-data.dr-chuck.net/opengeo?'

# Get the location from the user
address = input('Enter location: ').strip()

# Create the parameters
params = dict()
params['q'] = address

# Construct the URL
url = serviceurl + urllib.parse.urlencode(params)

print('Retrieving', url)

# Retrieve the JSON data
uh = urllib.request.urlopen(url)
data = uh.read().decode()

print('Retrieved', len(data), 'characters')

# Parse the JSON data
info = json.loads(data)

# Extract the plus code
plus_code = info['features'][0]['properties']['plus_code']

# Display the result
print('Plus code', plus_code)