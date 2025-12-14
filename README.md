# Stockfish Engine Integration

Async-friendly Stockfish engine integration for Python using `python-chess`. Provides an easy-to-use API for analyzing chess positions with configurable strength based on Elo ratings.

## Features

- 🔄 **Async-friendly API** - Built with `asyncio` for non-blocking analysis
- 🎯 **Elo-based strength control** - Map Elo ratings (1200-3000) to engine settings
- 🎲 **Comprehensive analysis** - Returns best move (UCI + SAN), evaluation, and principal variation
- 🛡️ **Robust error handling** - Gracefully handles invalid paths, FEN errors, and engine crashes
- 🔧 **Flexible configuration** - Auto-detect or manually specify Stockfish binary location
- ✅ **Well-tested** - Comprehensive unit tests included

## Requirements

- Python 3.8 or higher
- Stockfish chess engine (not included)

## Installation

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

Or for development (includes testing tools):

```bash
pip install -r requirements-dev.txt
```

### 2. Download and install Stockfish

Stockfish is a free, open-source chess engine. Download it from the official website:

**Official Download:** https://stockfishchess.org/download/

#### Linux

```bash
# Ubuntu/Debian
sudo apt-get install stockfish

# Or download manually and extract
wget https://github.com/official-stockfish/Stockfish/releases/latest/download/stockfish-ubuntu-x86-64-avx2.tar
tar -xf stockfish-ubuntu-x86-64-avx2.tar
sudo mv stockfish/stockfish-ubuntu-x86-64-avx2 /usr/local/bin/stockfish
sudo chmod +x /usr/local/bin/stockfish
```

#### macOS

```bash
# Using Homebrew
brew install stockfish

# Or download manually from https://stockfishchess.org/download/
```

#### Windows

1. Download the Windows binary from https://stockfishchess.org/download/
2. Extract the executable to a folder (e.g., `C:\stockfish\stockfish.exe`)
3. Add to PATH or specify the full path when using the library

### 3. Configure Stockfish path

The library will attempt to auto-detect Stockfish in the following order:

1. `STOCKFISH_PATH` environment variable
2. System PATH (`which stockfish`)
3. Common installation locations:
   - `/usr/local/bin/stockfish`
   - `/usr/bin/stockfish`
   - `/opt/stockfish/stockfish`
   - `~/stockfish`
   - `~/bin/stockfish`
   - `./stockfish`

**Recommended:** Set the `STOCKFISH_PATH` environment variable:

```bash
# Linux/macOS
export STOCKFISH_PATH=/usr/local/bin/stockfish

# Windows (PowerShell)
$env:STOCKFISH_PATH = "C:\stockfish\stockfish.exe"

# Windows (CMD)
set STOCKFISH_PATH=C:\stockfish\stockfish.exe
```

Add this to your shell profile (`.bashrc`, `.zshrc`, etc.) to make it permanent.

## Quick Start

### Basic Usage

```python
import asyncio
from stockfish_integration import StockfishEngine

async def analyze_position():
    # Starting position in FEN notation
    starting_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
    
    # Use async context manager
    async with StockfishEngine() as engine:
        # Analyze at 2000 Elo strength
        result = await engine.analyze(starting_fen, elo=2000, time_limit=1.0)
        
        print(f"Best Move: {result.best_move_san} ({result.best_move_uci})")
        print(f"Evaluation: {result.evaluation}")
        print(f"Principal Variation: {result.principal_variation}")

asyncio.run(analyze_position())
```

### Specifying Custom Engine Path

```python
from stockfish_integration import StockfishEngine

async with StockfishEngine(engine_path="/path/to/stockfish") as engine:
    result = await engine.analyze(fen, elo=2000)
```

### Analyzing Multiple Positions

```python
positions = [
    "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
    "rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2",
]

async with StockfishEngine() as engine:
    results = await engine.analyze_multiple(positions, elo=2000, time_limit=1.0)
    for result in results:
        print(result)
```

### Maximum Strength Analysis

```python
# Omit elo parameter for maximum strength
async with StockfishEngine() as engine:
    result = await engine.analyze(fen, elo=None, time_limit=2.0)
```

## API Reference

### `StockfishEngine`

Main class for engine interaction.

#### Constructor

```python
StockfishEngine(engine_path: Optional[str] = None)
```

- `engine_path`: Path to Stockfish binary. If `None`, attempts auto-detection.
- Raises `EngineNotFoundError` if binary cannot be found.

#### Methods

##### `async analyze(fen: str, elo: Optional[int] = None, time_limit: float = 1.0) -> AnalysisResult`

Analyze a chess position.

**Parameters:**
- `fen`: Position in FEN (Forsyth-Edwards Notation)
- `elo`: Elo rating for engine strength (1200-3000). If `None`, uses maximum strength.
- `time_limit`: Time limit for analysis in seconds

**Returns:** `AnalysisResult` object

**Raises:**
- `ValueError`: If FEN is invalid or Elo is out of range
- `EngineError`: If analysis fails

##### `async analyze_multiple(positions: List[str], elo: Optional[int] = None, time_limit: float = 1.0) -> List[AnalysisResult]`

Analyze multiple positions sequentially.

##### `async start()`

Manually start the engine process.

##### `async close()`

Close the engine process gracefully.

### `AnalysisResult`

Data class containing analysis results.

**Attributes:**
- `best_move_uci` (str): Best move in UCI notation (e.g., "e2e4")
- `best_move_san` (str): Best move in Standard Algebraic Notation (e.g., "e4")
- `evaluation` (str): Human-readable evaluation (e.g., "+0.25", "Mate in 3")
- `evaluation_cp` (Optional[int]): Evaluation in centipawns (None if mate)
- `is_mate` (bool): Whether position is a forced mate
- `mate_in` (Optional[int]): Moves until mate (None if not mate)
- `principal_variation` (str): Principal variation in SAN
- `pv_moves` (List[str]): List of PV moves

### `elo_to_engine_settings(elo: int) -> Dict[str, int]`

Convert Elo rating to engine settings.

**Parameters:**
- `elo`: Elo rating (1200-3000)

**Returns:** Dictionary with `depth` and `skill_level` keys

**Raises:** `ValueError` if Elo is out of range

## Elo to Engine Settings Mapping

The library maps Elo ratings to Stockfish depth and skill level settings:

| Elo Range | Skill Level | Depth | Description |
|-----------|-------------|-------|-------------|
| 1200-1350 | 0 | 1 | Beginner |
| 1351-1500 | 1 | 2 | Novice |
| 1501-1650 | 3 | 3 | Intermediate |
| 1651-1800 | 5 | 5 | Advanced |
| 1801-2000 | 8 | 8 | Club Player |
| 2001-2200 | 11 | 10 | Expert |
| 2201-2400 | 14 | 12 | Candidate Master |
| 2401-2600 | 17 | 15 | Master |
| 2601-2800 | 19 | 18 | International Master |
| 2801-3000 | 20 | 20 | Grandmaster |

## Error Handling

The library provides specific exceptions for different error scenarios:

```python
from stockfish_integration import (
    StockfishEngine,
    EngineError,
    EngineNotFoundError,
    EngineProcessError,
)

try:
    async with StockfishEngine() as engine:
        result = await engine.analyze(fen, elo=2000)
except EngineNotFoundError:
    print("Stockfish binary not found. Please configure STOCKFISH_PATH.")
except EngineProcessError:
    print("Engine process crashed or terminated unexpectedly.")
except EngineError as e:
    print(f"Analysis error: {e}")
except ValueError as e:
    print(f"Invalid input: {e}")
```

## CLI Example

A command-line example is provided in `examples/analyze_position.py`:

```bash
# Auto-detect Stockfish
python examples/analyze_position.py

# Specify custom path
python examples/analyze_position.py /path/to/stockfish
```

The example demonstrates:
- Analyzing the starting position at different Elo levels
- Analyzing various chess positions
- Maximum strength analysis
- Error handling

## Running Tests

The project includes comprehensive unit tests.

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest

# Run with coverage
pytest --cov=stockfish_integration --cov-report=html

# Run specific test file
pytest tests/test_elo_mapping.py

# Run without Stockfish-dependent tests (if Stockfish not installed)
pytest tests/test_elo_mapping.py tests/test_config.py
```

**Note:** Some tests require a valid Stockfish installation. Set `STOCKFISH_PATH` or install Stockfish system-wide to run all tests.

## Development

### Project Structure

```
.
├── src/
│   └── stockfish_integration/
│       ├── __init__.py          # Package exports
│       ├── engine.py            # Main engine class
│       ├── elo_mapping.py       # Elo to settings conversion
│       └── config.py            # Configuration management
├── tests/
│   ├── test_engine.py           # Engine tests
│   ├── test_elo_mapping.py      # Elo mapping tests
│   └── test_config.py           # Config tests
├── examples/
│   └── analyze_position.py      # CLI example
├── requirements.txt             # Runtime dependencies
├── requirements-dev.txt         # Development dependencies
├── pyproject.toml              # Project configuration
└── README.md                   # This file
```

### Code Style

The project follows standard Python conventions:
- PEP 8 style guide
- Type hints for better code clarity
- Docstrings for all public APIs
- Async/await for asynchronous operations

## Troubleshooting

### Stockfish not found

**Error:** `EngineNotFoundError: Stockfish binary not found`

**Solutions:**
1. Install Stockfish (see Installation section)
2. Set `STOCKFISH_PATH` environment variable
3. Pass explicit path to `StockfishEngine(engine_path="/path/to/stockfish")`

### Permission denied

**Error:** Permission denied when trying to execute Stockfish

**Solution:** Make the binary executable:
```bash
chmod +x /path/to/stockfish
```

### Engine crashes

**Error:** `EngineProcessError: Engine process terminated unexpectedly`

**Solutions:**
1. Ensure you have the correct Stockfish binary for your system architecture
2. Update to the latest version of Stockfish
3. Check system resources (memory, CPU)

### Invalid FEN

**Error:** `ValueError: Invalid FEN`

**Solution:** Verify your FEN string is correctly formatted. Use an online FEN validator if needed.

## License

This project is provided as-is for integration purposes. 

**Note:** Stockfish itself is licensed under the GNU General Public License v3.0. See https://github.com/official-stockfish/Stockfish for details.

## Contributing

Contributions are welcome! Please ensure:
- All tests pass
- New features include tests
- Code follows existing style conventions
- Documentation is updated

## Acknowledgments

- **Stockfish** - The powerful open-source chess engine: https://stockfishchess.org/
- **python-chess** - The excellent chess library for Python: https://python-chess.readthedocs.io/

## Support

For issues, questions, or suggestions, please open an issue on the project repository.
