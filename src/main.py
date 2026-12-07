"""Entry point."""

import sys


def main(argv=None):
    argv = argv or sys.argv[1:]
    print("hello from", __file__)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
