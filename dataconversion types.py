Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#datatype conversions
int(4)
4
int(8.8)
8
int("revanth")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("revanth")
ValueError: invalid literal for int() with base 10: 'revanth'
int(4+7j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(4+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
float(4)
4.0
float(2.2)
2.2
float("revanth")
Traceback (most recent call last):
  File "<pyshell#9>", line 1, in <module>
    float("revanth")
ValueError: could not convert string to float: 'revanth'
float(3+3j)
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    float(3+3j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
>>> string(3)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    string(3)
NameError: name 'string' is not defined. Did you forget to import 'string'?
>>> str(3)
'3'
>>> str(3.3)
'3.3'
>>> str(revanth)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    str(revanth)
NameError: name 'revanth' is not defined
>>> str("revanth")
'revanth'
>>> str(3+3j)
'(3+3j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> complex(2)
(2+0j)
>>> complex(2+2j)
(2+2j)
>>> complex("revanth")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    complex("revanth")
ValueError: complex() arg is a malformed string
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> bool(0)
False
>>> bool(3+2j)
True
bool("revanth")
True
bool(True)
True
bool(False)
False
