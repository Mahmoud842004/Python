import urllib.request
import ssl
from bs4 import BeautifulSoup

# تجاهل أخطاء شهادات SSL
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter - ')
html = urllib.request.urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, 'html.parser')

# جلب كل تاجات span
tags = soup('span')

count = 0
total = 0
for tag in tags:
    total += int(tag.contents[0])
    count += 1

print('Count', count)
print('Sum', total)