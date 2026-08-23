import random
print(random.randrange(1,10052))

print('Hola I am learning Python.', end=" "); print('python is awesome'); print("I'm learning python just to go deep in Web scraping.")


if 5 > 2:
        print("Five is greater than two")

#This is  a comment. I'm just writing it for practice!
x=5
x="sabtain"
y="programmers don't have life"
z="struggling to live in a competitive environment."
print(x)
print(y)
print(z)

print(125 + 19856)
print(1239)
print(12458*9632)
print(46562/123)


x= str(215253223)
y= int(125396234556)
z= float(158)

print(x)
print(y)
print(z)

S= 4545
x= 552
y="Ali"
z= 120.5

print(type(x))
print(type(y))
print(type(z))
print(S)


myvar="vbgnm"
my_var="ghjk"
_my_var="rfghj"
myVar="wertyu"
MYVAR="ertyucvj"
myvar2="rtupjhjusj"

print(myvar)
print(my_var)
print(_my_var)
print(myVar)
print(MYVAR)
print(myvar2)


x=y=z = "Orange"

print(x, end=" ")
print(y, end=" ")
print(z)

name = input("Enter your name: ")
print(name)

v=565
p=4582

print(v + p)


def myfunc():
        global x
        x= "python"
myfunc()

print(x)

x=1j

print(x)
print(type(x))

x= ('apple', 'banana', 'cherry')
print(x)
print(type(x))

x= {"age": "47", "name" : "cherry"}
print(x)
print(type(x))

x= range(1000)
print(x)
print(list(x))

x= frozenset({'apple', 'banana', 'cherry'})
print(x)
print(type(x))

x= True
print(x)
print(type(x))

x= b"Hola"
print(x)
print(type(x))

x= bytearray(200)
print(x)
print(type(x))

x= memoryview(bytes(10))
print(x)
print(type(x))

x= None
print(x)
print(type(x))

x= -631298774525685
print(x)
print(type(x))

x=13e9
print(x)
print(type(x))

x=3+5j
print(x)

x='2.9'
print(type(x))


a= """this is a multiline string,
you can use it to write a multiline essay or paragraph.
however you r very intelligent if you caught my mistake in the paragraph."""
print(a)

a= 'hola'
print(a[0])
print(a[1])
print(a[2])
print(a[3])

for x in "banana":
        print(x)

a="Pakistan"
print(len(a))

txt= "All things are free!"
print("free" in txt)

txt="All things are free for now!"
if "free" in txt: 
        print("Yes, free is present")

p="Pakistan"
print(p[1:])

p="Pakistan"
print(p.lower())

a=" Peter Parker"
print(a.strip())

a=" Peter Parker"
print(a.replace("P", "S"))

a="Peter Parker"
print(a.split())

age= 65
txt=f"I am john and i am {age} years old"
print(txt)

price= 65
txt=f"I am john and i am {price:.2f} years old"
print(txt)

txt=f"it is for {5645 * 363} usd"
print(txt)

txt=" we are so called \"Anonymous\" in the world"
print(txt)

print(10 > 9)
print(2>6)

a= 56232
b= 455656

if a > b :
        print("a wins")
else:
        print("b wins")        


print(bool(122.64552))
print(bool({}))
print(bool(""))

class myclass():
        def _len_(self):
                return 0
myobj = myclass()
print(bool(myobj))


def myfunction():
        return True
print(myfunction())



def myfunction():
        return True
if myfunction():
        print("Yes!")
else:
        print("No!")


x=200
print(isinstance(x, int))


print(1235+57456)

sum1= 1545 + 54656
sum2= sum1 + 2545674
sum3= sum2+ 4574564

print(sum1)
print(sum2)
print(sum3)

num=685

x="Weekend" if num > 700 else "Weekdays"
print(x)

num=685

x="Weekend" if num == 700 else "Week" if num == 685 else "Holidays"
print(x)

x=9
print(not(x>6 or x<10))

x=[1,2,3]
y=[1,2,3]

print(x == y)
print(x is y)

x= ['apple', 'banana', 'cherry']
print('banana' in x)

print((9+9)-(9+9))