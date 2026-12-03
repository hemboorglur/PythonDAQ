"""Tools for measuring the current–voltage characteristic of an LED."""

from pythondaq.run_experiment import run


def main() -> None:
    run(0.00, 3.31, 3)


if __name__ == "__main__":
    main()