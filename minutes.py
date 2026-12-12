import sys


def rounded_hours(minutes):
    return (minutes + 59) // 60


def main():
    minutes = int(sys.stdin.read())
    print(rounded_hours(minutes))


if __name__ == "__main__":
    main()
