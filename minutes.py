import sys

MINUTES_PER_HOUR = 60


def rounded_hours(minutes):
    return (minutes + MINUTES_PER_HOUR - 1) // MINUTES_PER_HOUR


def main():
    minutes = int(sys.stdin.read())
    print(rounded_hours(minutes))


if __name__ == "__main__":
    main()
