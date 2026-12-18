import sys
from enum import IntEnum
import primelist


class ErrorCode(IntEnum):
    NO_ERROR = 0
    NOT_ENOUGH_ARGUMENTS = 1
    INVALID_TYPE = 2
    INVALID_VALUE = 3


try:
    if len(sys.argv) < 3:
        raise IndexError("Missing parameters")

    try:
        left = int(sys.argv[1])
    except ValueError:
        raise TypeError("A must be an integer") from None

    try:
        right = int(sys.argv[2])
    except ValueError:
        raise TypeError("B must be an integer") from None

    if left < 1:
        raise ValueError("A must be a natural number")

    if right < 1:
        raise ValueError("B must be a natural number")

    if right < left:
        raise ValueError("B must not be less than A")

    r = primelist.prime_list(left, right)

    for n in r:
        print(n)
except IndexError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.NOT_ENOUGH_ARGUMENTS)
except TypeError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)
except ValueError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)
