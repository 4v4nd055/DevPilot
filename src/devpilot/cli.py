import argparse
import json
import shutil
import sys
from pathlib import Path

VERSION = "0.1.0"


def format_json(args):
    path = Path(args.file)

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        formatted = json.dumps(data, indent=4, ensure_ascii=False)

        if args.in_place:
            path.write_text(formatted + "\n", encoding="utf-8")
            print(f"Formatted successfully: {path}")
        else:
            print(formatted)

        return 0

    except FileNotFoundError:
        print(f"Error: File not found: {path}", file=sys.stderr)
    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}", file=sys.stderr)
    except OSError as error:
        print(f"File error: {error}", file=sys.stderr)

    return 1


def validate_json(args):
    path = Path(args.file)

    try:
        json.loads(path.read_text(encoding="utf-8"))
        print(f"Valid JSON: {path}")
        return 0

    except FileNotFoundError:
        print(f"Error: File not found: {path}", file=sys.stderr)
    except json.JSONDecodeError as error:
        print(f"Invalid JSON: {error}", file=sys.stderr)
    except OSError as error:
        print(f"File error: {error}", file=sys.stderr)

    return 1


def organize_files(args):
    folder = Path(args.directory)

    if not folder.exists() or not folder.is_dir():
        print(f"Error: Directory not found: {folder}", file=sys.stderr)
        return 1

    files = [item for item in folder.iterdir() if item.is_file()]

    if not files:
        print("No files to organize.")
        return 0

    for file in files:
        category = file.suffix.lower().lstrip(".") or "no_extension"
        destination = folder / category / file.name

        counter = 1
        while destination.exists():
            destination = folder / category / f"{file.stem}_{counter}{file.suffix}"
            counter += 1

        if args.apply:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(file), str(destination))
            print(f"Moved: {file.name} -> {category}/{destination.name}")
        else:
            print(f"Preview: {file.name} -> {category}/{destination.name}")

    if not args.apply:
        print("\nPreview only. Use --apply to move the files.")

    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="devpilot",
        description="DevPilot - Open-source developer productivity toolkit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"DevPilot {VERSION}"
    )

    commands = parser.add_subparsers(dest="command", required=True)

    formatter = commands.add_parser(
        "format-json",
        help="Format a JSON file"
    )
    formatter.add_argument("file", help="JSON file path")
    formatter.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite the original file"
    )
    formatter.set_defaults(func=format_json)

    validator = commands.add_parser(
        "validate-json",
        help="Validate a JSON file"
    )
    validator.add_argument("file", help="JSON file path")
    validator.set_defaults(func=validate_json)

    organizer = commands.add_parser(
        "organize",
        help="Organize files into folders by extension"
    )
    organizer.add_argument(
        "directory",
        help="Directory containing files to organize"
    )
    organizer.add_argument(
        "--apply",
        action="store_true",
        help="Actually move files instead of previewing"
    )
    organizer.set_defaults(func=organize_files)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
