# English Learning CLI

A simple CLI application for learning English phrases from Polish sentences.

## Installation

This project uses Poetry for dependency management:

```bash
# Clone the repository
git clone <repository-url>
cd english

# Install dependencies
poetry install
```

## Usage

You can run the application using Poetry:

```bash
poetry run english
```

Or after installing the package:

```bash
english
```

### Options

- `--show` / `-s`: Show the English translation immediately
- `--no-show` / `-n`: Don't show the translation immediately (default)

## Data

The application uses a CSV file with Polish-English sentence pairs located at `data/sentences.csv`. You can add more sentences to this file.

## License

[MIT](LICENSE)
