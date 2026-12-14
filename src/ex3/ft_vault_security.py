def read_file(path: str) -> str:
    with open(path) as f:
        return f.read()


def write_file(path: str, text: str) -> None:
    with open(path, "w") as f:
        f.write(text)


def secure_archive(
    path: str,
    mode: str = "r",
    text: str | None = None,
) -> tuple[bool, str]:
    try:
        match mode:
            case "r":
                return (True, read_file(path))
            case "w":
                if text is None:
                    return (False, "No content to write")
                write_file(path, text)
                return (True, "Content successfully written to file")
            case _:
                return (False, f"Invalid mode '{mode}': expected 'r' or 'w'")
    except (OSError, UnicodeDecodeError, ValueError) as e:
        return (False, f"{e}")


def main() -> None:
    print("=== Cyber Archives Security ===")
    print()

    print("Using 'secure_archive' to read from a nonexistent file:")
    result = secure_archive("/not/existing/file")
    print(result)
    print()

    print("Using 'secure_archive' to read from an inaccessible file:")
    result = secure_archive("/etc/master.passwd")
    print(result)
    print()

    print("Using 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)
    print()

    print("Using 'secure_archive' to write previous content to a new file:")
    ok, content = result
    if ok:
        result = secure_archive("new_fragment.txt", "w", content)
    else:
        result = (False, f"Nothing to write: previous read failed ({content})")
    print(result)


if __name__ == "__main__":
    main()
