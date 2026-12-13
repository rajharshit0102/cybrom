
w = {10, 34, 2, 56, 78, 43, 5, 6, 90, 88}

s = int(input("Enter any number: "))

if s in w:
    w.discard(s)
    print("Updated set:", w)
else:
    print("Not found")
