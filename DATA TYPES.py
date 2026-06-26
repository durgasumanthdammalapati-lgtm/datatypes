Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatypes
>>> a=10
>>> type(a)
<class 'int'>
>>> b=4.5
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d = "codegnan"
>>> type(d)
<class 'str'>
>>> e='''course'''
>>> type(e)
<class 'str'>
>>> d=4+7j
>>> print(d)
(4+7j)
>>> print(type(d))
<class 'complex'>
>>> f=True
>>> print(f)
True
>>> print(type(f))
<class 'bool'>
>>> g=true
Traceback (most recent call last):
  File "<pyshell#17>", line 1, in <module>
    g=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> g=True
>>> print(g)
True
>>> print(type(g))
<class 'bool'>
>>> h=False
>>> print(type(h))
<class 'bool'>
>>> #datatype conversions
>>> #int
