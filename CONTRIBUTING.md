# Contributing to Stockfish Integration

Thank you for your interest in contributing! This guide will help you get started.

## Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install development dependencies**
   ```bash
   pip install -e .
   pip install -r requirements-dev.txt
   ```

4. **Install Stockfish** (required for full test suite)
   - Follow instructions in [SETUP.md](SETUP.md)
   - Set `STOCKFISH_PATH` environment variable

## Running Tests

```bash
# Run all tests (requires Stockfish)
pytest

# Run without Stockfish-dependent tests
pytest tests/test_elo_mapping.py tests/test_config.py

# Run with coverage
pytest --cov=stockfish_integration --cov-report=html

# Run specific test
pytest tests/test_elo_mapping.py::TestEloMapping::test_minimum_elo -v
```

## Code Style

- Follow PEP 8 guidelines
- Use type hints for all function parameters and return values
- Write docstrings for all public functions and classes
- Include Args, Returns, and Raises sections in docstrings
- Keep functions focused and single-purpose
- Prefer async/await over callbacks

### Example Function
```python
async def analyze(
    self,
    fen: str,
    elo: Optional[int] = None,
    time_limit: float = 1.0,
) -> AnalysisResult:
    """
    Analyze a chess position given in FEN notation.
    
    Args:
        fen: Position in FEN (Forsyth-Edwards Notation)
        elo: Elo rating for engine strength (1200-3000). If None, uses
             maximum strength.
        time_limit: Time limit for analysis in seconds (default: 1.0)
        
    Returns:
        AnalysisResult containing best move, evaluation, and PV
        
    Raises:
        EngineError: If analysis fails
        ValueError: If FEN is invalid or Elo is out of range
    """
    # Implementation here
```

## Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write or update tests for your changes
   - Ensure all tests pass
   - Update documentation if needed

3. **Commit your changes**
   ```bash
   git add .
   git commit -m "Description of your changes"
   ```

4. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

## What to Contribute

### Bug Fixes
- Fix issues reported in the issue tracker
- Include tests that verify the fix
- Reference the issue number in your PR

### New Features
- Discuss the feature in an issue first
- Ensure it fits the project scope
- Include comprehensive tests
- Update documentation

### Documentation
- Fix typos or improve clarity
- Add examples
- Improve setup instructions

### Tests
- Increase test coverage
- Add edge case tests
- Add integration tests

## Testing Guidelines

- **Unit tests**: Test individual functions in isolation
- **Integration tests**: Test components working together
- **Acceptance tests**: Test end-to-end user scenarios
- Use fixtures for common test data
- Mock external dependencies when appropriate
- Test error handling and edge cases

## Documentation Guidelines

- Update README.md for user-facing changes
- Update docstrings for API changes
- Add examples for new features
- Keep SETUP.md current with setup process
- Update ACCEPTANCE_CRITERIA.md for requirement changes

## Project Structure

```
src/stockfish_integration/
├── __init__.py          # Package exports
├── engine.py            # Main StockfishEngine class
├── elo_mapping.py       # Elo to settings conversion
└── config.py            # Configuration management

tests/
├── test_engine.py       # Engine integration tests
├── test_elo_mapping.py  # Elo mapping unit tests
├── test_config.py       # Configuration tests
└── test_integration.py  # Acceptance criteria tests

examples/
└── analyze_position.py  # CLI example
```

## Common Tasks

### Adding a new Elo mapping level
1. Update `elo_to_engine_settings()` in `src/stockfish_integration/elo_mapping.py`
2. Add tests in `tests/test_elo_mapping.py`
3. Update the mapping table in README.md

### Adding a new analysis parameter
1. Add parameter to `StockfishEngine.analyze()` in `src/stockfish_integration/engine.py`
2. Update `AnalysisResult` dataclass if needed
3. Add tests in `tests/test_engine.py`
4. Update API documentation in README.md

### Adding error handling
1. Create exception class in `src/stockfish_integration/engine.py`
2. Export from `__init__.py`
3. Add tests for the error condition
4. Document in README.md error handling section

## Questions?

- Check existing issues and discussions
- Review the documentation in README.md
- Look at existing code for patterns and examples

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow

Thank you for contributing! 🎉
