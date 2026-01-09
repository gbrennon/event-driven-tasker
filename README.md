# Event-Driven Tasker

This project uses `uv` for dependency management. Here's how to get started locally.

## Prerequisites

- Python 3.8 or higher
- `uv` installed (recommended: `pip install uv` or follow [uv's installation guide](https://uv.readthedocs.io/en/latest/installation.html))

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/event-driven-tasker.git
   cd event-driven-tasker
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

## Development Dependencies

- **pytest** and **pytest-cov** are installed in the `dev` group for testing
- **mkdocs** is installed in the `docs` group for documentation

## Running Tests

Run tests with:
```bash
uv run pytest --cov=event_driven_tasker
```

## Building Documentation

Build and serve documentation with:
```bash
uv run mkdocs serve
```

Build documentation:
```bash
uv run mkdocs build
```

Deploy documentation:
```bash
uv run mkdocs deploy
```

## Project Structure

- `pyproject.toml` - Project configuration and dependencies
- `uv.lock` - Lock file for reproducible builds
- `README.md` - This file

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests: `uv run pytest --cov=event_driven_tasker`
4. Build docs: `uv run mkdocs serve`
5. Submit a pull request
