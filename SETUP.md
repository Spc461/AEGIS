# Quick Setup Guide

This guide will help you get started with the Stockfish Engine Integration in under 5 minutes.

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Step 1: Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Or for development (includes testing tools)
pip install -r requirements-dev.txt
```

## Step 2: Install Stockfish

### Option A: Package Manager (Recommended)

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install stockfish
```

#### macOS
```bash
brew install stockfish
```

### Option B: Manual Download

1. Visit https://stockfishchess.org/download/
2. Download the appropriate binary for your system
3. Extract and place in a known location (e.g., `/usr/local/bin/stockfish`)
4. Make it executable: `chmod +x /path/to/stockfish`

## Step 3: Configure Stockfish Path

### Option A: Environment Variable (Recommended)

Add to your `.bashrc`, `.zshrc`, or shell profile:

```bash
export STOCKFISH_PATH=/usr/local/bin/stockfish
```

Then reload your shell or run: `source ~/.bashrc`

### Option B: Specify in Code

```python
from stockfish_integration import StockfishEngine

engine = StockfishEngine(engine_path="/path/to/stockfish")
```

## Step 4: Verify Installation

Run the example script:

```bash
python examples/analyze_position.py
```

If everything is set up correctly, you should see chess position analysis output.

## Step 5: Use in Your Code

```python
import asyncio
from stockfish_integration import StockfishEngine

async def main():
    fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    
    async with StockfishEngine() as engine:
        result = await engine.analyze(fen, elo=2000, time_limit=1.0)
        print(f"Best move: {result.best_move_san}")
        print(f"Evaluation: {result.evaluation}")

asyncio.run(main())
```

## Troubleshooting

### "Stockfish binary not found"

**Solution 1:** Set the STOCKFISH_PATH environment variable:
```bash
export STOCKFISH_PATH=/path/to/stockfish
```

**Solution 2:** Pass the path explicitly:
```python
engine = StockfishEngine(engine_path="/path/to/stockfish")
```

**Solution 3:** Add Stockfish to your system PATH

### "Permission denied"

Make sure the Stockfish binary is executable:
```bash
chmod +x /path/to/stockfish
```

### Import errors

Make sure you've installed the dependencies:
```bash
pip install -r requirements.txt
```

## Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests (requires Stockfish installed)
pytest

# Run tests without Stockfish-dependent tests
pytest tests/test_elo_mapping.py tests/test_config.py
```

## Next Steps

- Read the full [README.md](README.md) for detailed API documentation
- Check out [examples/analyze_position.py](examples/analyze_position.py) for usage examples
- Review the test files in `tests/` for more examples

## Getting Help

If you encounter issues:
1. Check the [README.md](README.md) troubleshooting section
2. Verify Stockfish is installed: `stockfish` or `which stockfish`
3. Test Stockfish directly: `/path/to/stockfish` (should show UCI interface)
4. Open an issue with error details

## Resources

- Stockfish: https://stockfishchess.org/
- python-chess: https://python-chess.readthedocs.io/
- FEN notation: https://en.wikipedia.org/wiki/Forsyth%E2%80%93Edwards_Notation
