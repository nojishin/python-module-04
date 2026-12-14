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


def transform(content: str) -> str:
    result = content.replace("\n", "#\n")
    if content and not content.endswith("\n"):
        result += "#"
    return result


def print_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    if content and not content.endswith("\n"):
        print()
    print("\n---")


def save_file(path: str, content: str) -> None:
    # subject forbids `with` before ex3; file is closed in finally
    f: typing.IO[str] = open(path, "w")  # noqa: SIM115
    try:
        f.write(content)
    finally:
        f.close()


def recover(path: str) -> str | None:
    try:
        path.encode()
    except UnicodeEncodeError:
        print("Error: file name contains invalid characters")
        return None
    print(f"Accessing file '{path}'")

    try:
        content = read_file(path)
    except OSError as e:
        print(f"Error opening file '{path}': {e}")
        return None
    except UnicodeDecodeError as e:
        print(f"Error reading file '{path}': {e}")
        return None

    print_content(content)
    print(f"File '{path}' closed.")
    print()

    return content


def preserve(content: str) -> None:
    print("Transform data:")
    transformed = transform(content)
    print_content(transformed)

    try:
        write_path = input("Enter new file name (or empty): ")
    except (EOFError, KeyboardInterrupt):
        print()
        print("Input cancelled.")
        return
    except UnicodeDecodeError as e:
        print(f"Error reading input: {e}")
        return

    if not write_path:
        print("Not saving data.")
        return

    (f"Saving data to '{write_path}'")
    try:
        save_file(write_path, transformed)
    except (OSError, ValueError) as e:
        print(f"Error opening file '{write_path}': {e}")
        print("Data not saved.")
        return
    print(f"Data saved in file '{write_path}'.")


def main() -> None:
    argc = len(sys.argv)
    if argc != EXPECTED_ARGC:
        print("Usage: ft_ancient_creation.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = recover(sys.argv[1])
    if content is None:
        return
    preserve(content)


if __name__ == "__main__":
    main()
