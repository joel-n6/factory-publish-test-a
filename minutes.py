import sys


def main():
    minutes = int(sys.stdin.read())
    print((minutes + 59) // 60)


if __name__ == "__main__":
    main()
