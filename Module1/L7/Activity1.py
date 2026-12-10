# Python program to illustrate the use

# of 'is' identity operator


x = 5

if (type(x) is int):

    print("true")

else:

    print("false")

 
x = 5.5

if (type(x) is not float):

    print("true")

else:

    print("false")

 
x = 20

y = 20


if (x is y):

    print("x & y SAME identity")
   # Python pre-allocates and caches small integers (typically from -5 to 256)—a behavior known as integer interning. 
   # When x = 20 runs, Python creates/fetches that single 20 object. 
   # When y = 20 runs, Python points y to that same cached 20 object rather than making a duplicate. Because id(x) == id(y), x is y is True

 
y = 30

if (x is not y):

    print("x & y have DIFFERENT identity")