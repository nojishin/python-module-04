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


def lacks_final_newline(content: str) -> bool:
    return content != "" and not content.endswith("\n")


def transform(content: str) -> str:
    result = content.replace("\n", "#\n")
    if lacks_final_newline(content):
        result += "#"
    return result


def print_content(content: str) -> None:
    print("---\n")
    print(content, end="")
    if lacks_final_newline(content):
        print()
    print("\n---")


def save_file(path: str, content: str) -> None:
    # subject forbids `with` before ex3; file is closed in finally
    f: typing.IO[str] = open(path, "w")  # noqa: SIM115
    try:
        f.write(content)
    finally:
        f.close()


def print_error(message: str) -> None:
    sys.stdout.flush()
    print(f"[STDERR] {message}", file=sys.stderr)


def read_line(prompt: str) -> str:
    sys.stdout.write(prompt)
    sys.stdout.flush()
    line = sys.stdin.readline()
    if line == "":
        raise EOFError
    return line.removesuffix("\n")


def recover(path: str) -> str | None:
    try:
        path.encode()
    except UnicodeEncodeError:
        print_error("Error reading file name: invalid characters")
        return None
    print(f"Accessing file '{path}'")

    try:
        content = read_file(path)
    except OSError as e:
        print_error(f"Error opening file '{path}': {e}")
        return None
    except UnicodeDecodeError as e:
        print_error(f"Error reading file '{path}': {e}")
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
        save_path = read_line("Enter new file name (or empty): ")
    except (EOFError, KeyboardInterrupt):
        print()
        print("Input cancelled.")
        return
    except UnicodeDecodeError as e:
        print_error(f"Error reading input: {e}")
        return

    if not save_path:
        print("Not saving data.")
        return

    print(f"Saving data to '{save_path}'")
    try:
        save_file(save_path, transformed)
    except (OSError, ValueError) as e:
        print_error(f"Error opening file '{save_path}': {e}")
        print("Data not saved.")
        return
    print(f"Data saved in file '{save_path}'.")


def main() -> None:
    argc = len(sys.argv)
    if argc != EXPECTED_ARGC:
        print("Usage: ft_stream_management.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    content = recover(sys.argv[1])
    if content is None:
        return
    preserve(content)


if __name__ == "__main__":
    main()
