# DevPilot

**An open-source developer productivity toolkit built with Python.**

DevPilot provides simple command-line utilities that help developers automate repetitive tasks and work more efficiently.

## Features

- **JSON Formatter:** Format JSON files into readable, indented output.
- **JSON Validator:** Check JSON files for syntax errors.
- **File Organizer:** Organize files into folders based on their extensions.
- **Safe Preview:** Preview file organization before moving anything.

## Requirements

- Python 3.10 or newer.

## Installation

Clone the repository:

```bash
git clone https://github.com/4v4nd055/DevPilot.git
cd DevPilot
```

Install DevPilot:

```bash
python -m pip install -e .
```

## Usage

Show available commands:

```bash
devpilot --help
```

Check the version:

```bash
devpilot --version
```

### Format JSON

Print formatted JSON:

```bash
devpilot format-json data.json
```

Format the original file:

```bash
devpilot format-json data.json --in-place
```

### Validate JSON

```bash
devpilot validate-json data.json
```

### Organize files

Preview the changes first:

```bash
devpilot organize ./my-files
```

Actually move the files:

```bash
devpilot organize ./my-files --apply
```

The organizer creates folders based on file extensions. Files without extensions go into `no_extension`.

## Development

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

## Contributing

Contributions, bug reports, ideas, and improvements are welcome.

Please open an issue before making major changes.

## License

DevPilot is released under the MIT License. See [LICENSE](LICENSE).
