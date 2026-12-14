import sys
import typing

EXPECTED_ARGC = 2


def read_file(path: str) -> str:
    # subject forbids `with` before ex3; file is closed in finally
    f: typing.IO[str] = open(path)  # noqa: SIM115
    try:
        return f.read()
    finally:
        f.close()


def print_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    if content and not content.endswith("\n"):
        print()
    print("\n---")


def main() -> None:
    argc = len(sys.argv)
    if argc != EXPECTED_ARGC:
        print("Usage: ft_ancient_text.py <file>")
        return
    print("=== Cyber Archives Recovery ===")

    path = sys.argv[1]
    try:
        path.encode()
    except UnicodeEncodeError:
        print("Error: file name contains invalid characters")
        return
    print(f"Accessing file '{path}'")

    try:
        content = read_file(path)
    except OSError as e:
        print(f"Error opening file '{path}': {e}")
        return
    except UnicodeDecodeError as e:
        print(f"Error reading file '{path}': {e}")
        return

    print_content(content)
    print(f"File '{path}' closed.")


if __name__ == "__main__":
    main()
