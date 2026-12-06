import urllib.request
from bs4 import BeautifulSoup

url = 'http://py4e-data.dr-chuck.net/comments_42.html';
html = urllib.request.urlopen(url).read();
soup = BeautifulSoup(html, 'html.parser');

count = 0;
total = 0;
largest = None;
smallest = None;
average = 0;
tags = soup('span');
print('tags:', tags);

for tag in tags:
    print('Tag:',tag);
    print('Contents:', tag.contents[0]);
    count += 1;
    total += int(tag.contents[0]);
    if largest is None or int(tag.contents[0]) > largest:
        largest = int(tag.contents[0]);
    if smallest is None or int(tag.contents[0]) < smallest:
        smallest = int(tag.contents[0]);


average = total / count if count > 0 else 0;

# print('Count:', count);
# print('Sum:', total);
# print('Largest:', largest);
# print('Smallest:', smallest);
# print('Average:', average);