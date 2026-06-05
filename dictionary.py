Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a={"name":"guru","year":2026,"month":"june"}
>>> print(a)
{'name': 'guru', 'year': 2026, 'month': 'june'}
>>> type(a)
<class 'dict'>
>>> a.keys()
dict_keys(['name', 'year', 'month'])
>>> a.values()
dict_values(['guru', 2026, 'june'])
>>> a.items()
dict_items([('name', 'guru'), ('year', 2026), ('month', 'june')])
>>> a={"city","ctr","country":"india"}
SyntaxError: invalid syntax
>>> a={"city":"ctr","country":"india"}
>>> a.update({"state":"ap")}
SyntaxError: closing parenthesis ')' does not match opening parenthesis '{'
>>> a.updare({"state":"ap"})
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    a.updare({"state":"ap"})
AttributeError: 'dict' object has no attribute 'updare'. Did you mean: 'update'?
>>> 
>>> a.update({"state":"ap"})
>>> a
{'city': 'ctr', 'country': 'india', 'state': 'ap'}
>>> a.update({"state":"ap","distirict":"NTR"})
>>> a
{'city': 'ctr', 'country': 'india', 'state': 'ap', 'distirict': 'NTR'}
>>> a={"day":"thursday","date":4}
>>> a.setdefault("time",10)
10
>>> a
{'day': 'thursday', 'date': 4, 'time': 10}
>>> a={"name":"guru","mailidid":"guruprasad@codegnan.com"}
>>> a.get("name")
'guru'
>>> a
{'name': 'guru', 'mailidid': 'guruprasad@codegnan.com'}
>>> a{"name"}
SyntaxError: invalid syntax
>>> a["name"]
'guru'
>>> a.get("guru")
>>> a
{'name': 'guru', 'mailidid': 'guruprasad@codegnan.com'}
>>> a={"city":"vja","mobileno":9398595097,"mailid":"g@gmail1.com"}
>>> a.pop()
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0
a.pop("ciry")
Traceback (most recent call last):
  File "<pyshell#27>", line 1, in <module>
    a.pop("ciry")
KeyError: 'ciry'
a.pop("city")
'vja'
a
{'mobileno': 9398595097, 'mailid': 'g@gmail1.com'}
a.popitem()
('mailid', 'g@gmail1.com')
a
{'mobileno': 9398595097}
a={"date":4,"month":6,"time":10}
a.copy()
{'date': 4, 'month': 6, 'time': 10}
a
{'date': 4, 'month': 6, 'time': 10}
a.clear()
a
{}
a={"date":4,"month":6,"time":10}
len(a)
3
a={"name":"guru","city":"vij":"name":"pooja"}
SyntaxError: invalid syntax
a={"name":"guru","city":"vij","name":"pooja"}
print(a)
{'name': 'pooja', 'city': 'vij'}
a={"name":"python"}
a.index("name")
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    a.index("name")
AttributeError: 'dict' object has no attribute 'index'
a={"idons":[10,20,30],"name":["guru","prasad","pream"],"marks":[70,80,90]}
print(a)
{'idons': [10, 20, 30], 'name': ['guru', 'prasad', 'pream'], 'marks': [70, 80, 90]}
type(a)
<class 'dict'>
a.keys()
dict_keys(['idons', 'name', 'marks'])
a.values()
dict_values([[10, 20, 30], ['guru', 'prasad', 'pream'], [70, 80, 90]])
a.items()
dict_items([('idons', [10, 20, 30]), ('name', ['guru', 'prasad', 'pream']), ('marks', [70, 80, 90])])
