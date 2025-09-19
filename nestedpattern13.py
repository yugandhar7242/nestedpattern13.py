### 1.centered pyramid pattern

n = 5
for i in range(1, n+1):
    print(" "*(n-i) + "* " * i)


### 2.diamond pattern:
n = 5
# Upper part
for i in range(1, n+1):
    print(" "*(n-i) + "* " * i)
# Lower part
for i in range(n-1, 0, -1):
    print(" "*(n-i) + "* " * i)



### 3. left-Aligned half diamond:

n = 5
# Upper part
for i in range(1, n+1):
    print("* " * i)
# Lower part
for i in range(n-1, 0, -1):
    print("* " * i)


### 4. right-Aligned half diamond:
n = 5
# Upper part
for i in range(1, n+1):
    print(" "*(n-i) + "* " * i)
# Lower part
for i in range(n-1, 0, -1):
    print(" "*(n-i) + "* " * i)
