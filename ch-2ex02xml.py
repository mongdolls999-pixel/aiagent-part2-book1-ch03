import xml.etree.ElementTree as ET

xml_data = """
<books>
  <book>
    <title>파이썬 입문</title>
    <age>20대</age>
  </book>
</books>
"""

root = ET.fromstring(xml_data)

for book in root.findall("book"):
    print(book.find("title").text)
