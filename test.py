import urllib.request
from bs4 import BeautifulSoup

html = '''
<html>
  <body>
    <h1>أصدقائي</h1>
    <a href="http://a.com">أحمد</a>
    <a href="http://b.com">محمد</a>
    <a href="http://c.com">سارة</a>
    <p>فقرة عادية</p>
  </body>
</html>
'''
soup = BeautifulSoup(html, 'html.parser');
tags = soup.find_all('a');
print(len(tags));

for tag in tags:
    print(tag.get_text(), tag['href']);