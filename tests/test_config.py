"""Tests for engine configuration."""

import os
import tempfile
from pathlib import Path
import pytest
from stockfish_integration.config import EngineConfig


class TestEngineConfig:
    """Test engine configuration management."""
    
    def test_explicit_path(self, tmp_path):
        """Test providing explicit engine path."""
        # Create a dummy executable
        engine_file = tmp_path / "stockfish"
        engine_file.write_text("#!/bin/bash\necho 'dummy'")
        engine_file.chmod(0o755)
        
        config = EngineConfig(str(engine_file))
        assert config.engine_path == str(engine_file)
        assert config.validate()
    
    def test_invalid_path(self):
        """Test invalid engine path."""
        config = EngineConfig("/nonexistent/path/to/stockfish")
        assert not config.validate()
    
    def test_non_executable_path(self, tmp_path):
        """Test path that exists but is not executable."""
        engine_file = tmp_path / "stockfish"
        engine_file.write_text("not executable")
        # Don't set executable permission
        
        config = EngineConfig(str(engine_file))
        assert not config.validate()
    
    def test_env_variable(self, tmp_path, monkeypatch):
        """Test STOCKFISH_PATH environment variable."""
        # Create a dummy executable
        engine_file = tmp_path / "stockfish"
        engine_file.write_text("#!/bin/bash\necho 'dummy'")
        engine_file.chmod(0o755)
        
        # Set environment variable
        monkeypatch.setenv("STOCKFISH_PATH", str(engine_file))
        
        config = EngineConfig()
        assert config.engine_path == str(engine_file)
        assert config.validate()
    
    def test_directory_not_file(self, tmp_path):
        """Test that directory is not accepted as valid path."""
        config = EngineConfig(str(tmp_path))
        assert not config.validate()
