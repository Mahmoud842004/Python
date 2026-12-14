# import urllib.request
# import json

# # Step 1: Get the URL from the user
# url = input("Enter location: ")
# print('Retrieving ',url);
# uh = urllib.request.urlopen(url)
# data = uh.read().decode();

# info = json.loads(data);

# sum = 0;
# print('User count: ', len(info["comments"]))
# for comment in info["comments"]:
#     sum = sum + comment['count'];

# print('Sum: ', sum)

import urllib.request
import json

# Get the URL from the user
url = input("Enter location: ")

# Retrieve the data
print("Retrieving", url)
uh = urllib.request.urlopen(url)
data = uh.read().decode()

print("Retrieved", len(data), "characters")

# Parse JSON data
info = json.loads(data)

# Extract the comments list
comments = info["comments"]

# Calculate the sum
total = 0

for comment in comments:
    number = comment["count"]
    total = total + number

# Display the results
print("Count:", len(comments))
print("Sum:", total)