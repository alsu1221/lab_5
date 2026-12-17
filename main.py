import sys
import primelist

if len(sys.argv) < 3:
    print("Missing parameters", file=sys.stderr)
    sys.exit(1)

try:
    left = int(sys.argv[1])
except ValueError:
    print("A must be an integer", file=sys.stderr)
    sys.exit(2)

try:
    right = int(sys.argv[2])
except ValueError:
    print("B must be an integer", file=sys.stderr)
    sys.exit(2)

if left < 1:
    print("A must be a natural number", file=sys.stderr)
    sys.exit(3)

if right < 1:
    print("B must be a natural number", file=sys.stderr)
    sys.exit(3)

if right < left:
    print("B must not be less than A", file=sys.stderr)
    sys.exit(3)

r = primelist.prime_list(left, right)

for n in r:
    print(n)
