import sys
import primelist

left = int(sys.argv[1])
right = int(sys.argv[2])

r = primelist.prime_list(left, right)

for n in r:
    print(n)
