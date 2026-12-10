def add(a, b):
    a, b = b, a
    
    return a + b



for num in range(2, 6):
    print("abc", num)
    add(1, 2)
print("end")