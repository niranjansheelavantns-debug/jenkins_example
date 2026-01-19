import sys
if len(sys.argv) == 2:
    num = int(sys.argv[1])
else:
    num = 5
for i in range(1, 11):
    print(num, "x", i, "=", num * i)