import sys
from enum import IntEnum
import primelist


class ErrorCode(IntEnum):
    NO_ERROR = 0
    NOT_ENOUGH_ARGUMENTS = 1
    INVALID_TYPE = 2
    INVALID_VALUE = 3


if len(sys.argv) < 3:
    print("Missing parameters", file=sys.stderr)
    sys.exit(ErrorCode.NOT_ENOUGH_ARGUMENTS)

try:
    left = int(sys.argv[1])
except ValueError:
    print("A must be an integer", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)

try:
    right = int(sys.argv[2])
except ValueError:
    print("B must be an integer", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)

if left < 1:
    print("A must be a natural number", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)

if right < 1:
    print("B must be a natural number", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)

if right < left:
    print("B must not be less than A", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)

r = primelist.prime_list(left, right)

for n in r:
    print(n)
