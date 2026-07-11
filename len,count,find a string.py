Python 3.13.1 (tags/v3.13.1:0671451, Dec  3 2024, 19:06:28) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#len
a="codegnan"
len(a)
8
b="kanneganti Himaja"
len(b)
17
c="i love python"
len(c)
13
d=""
len(d)
0
e=" "
len(e)
1
>>> #count
>>> a="twinkle twinkle little star"
>>> a.count(a)
1
>>> a.count(1)
Traceback (most recent call last):
  File "<pyshell#14>", line 1, in <module>
    a.count(1)
TypeError: count() argument 1 must be str, not int
>>> a.count("l")
4
>>> a.count("e")
3
>>> a.count("a")
1
>>> a.count("twinkle")
2
>>> #find a string
>>> a="python"
>>> a.find("l")
-1
>>> b.find("l")
-1
>>> a.find("n")
5
>>> a.find("python")
0
>>> b="hello")
SyntaxError: unmatched ')'
>>> b="hello"
>>> a.find("l")
-1
>>> b.find("l")
2
