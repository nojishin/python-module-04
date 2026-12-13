import sys
import typing

EXPECTED_ARGC = 2


def read_file(file: str) -> str:
    # subject forbids `with` before ex3; file is closed in finally
    f: typing.IO[str] = open(file)  # noqa: SIM115
    try:
        return f.read()
    finally:
        f.close()


def main() -> None:
    argc = len(sys.argv)
    if argc != EXPECTED_ARGC:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")

    file = sys.argv[1]
    try:
        file.encode()
    except UnicodeEncodeError:
        print("Error: file name contains invalid characters")
        return
    print(f"Accessing file '{file}'")

    try:
        content = read_file(file)
    except OSError as e:
        print(f"Error opening file '{file}': {e}")
        return
    except UnicodeDecodeError as e:
        print(f"Error reading file '{file}': {e}")
        return

    print("---")
    print(content, end="")
    if content and not content.endswith("\n"):
        print()
    print("---")
    print(f"File '{file}' closed.")


if __name__ == "__main__":
    main()
