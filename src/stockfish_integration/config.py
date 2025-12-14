"""
Configuration management for Stockfish engine.
"""

import os
import shutil
from pathlib import Path
from typing import Optional


class EngineConfig:
    """Configuration for Stockfish engine location and settings."""
    
    def __init__(self, engine_path: Optional[str] = None):
        """
        Initialize engine configuration.
        
        Args:
            engine_path: Path to Stockfish binary. If None, will attempt to
                        find it in common locations or environment variable.
        """
        self.engine_path = engine_path or self._find_stockfish()
    
    def _find_stockfish(self) -> Optional[str]:
        """
        Attempt to locate Stockfish binary.
        
        Checks in order:
        1. STOCKFISH_PATH environment variable
        2. System PATH
        3. Common installation locations
        
        Returns:
            Path to Stockfish binary if found, None otherwise
        """
        # Check environment variable
        env_path = os.environ.get("STOCKFISH_PATH")
        if env_path and self._is_valid_path(env_path):
            return env_path
        
        # Check if 'stockfish' is in system PATH
        system_stockfish = shutil.which("stockfish")
        if system_stockfish:
            return system_stockfish
        
        # Check common installation locations
        common_paths = [
            "/usr/local/bin/stockfish",
            "/usr/bin/stockfish",
            "/opt/stockfish/stockfish",
            str(Path.home() / "stockfish"),
            str(Path.home() / "bin" / "stockfish"),
            "./stockfish",
        ]
        
        for path in common_paths:
            if self._is_valid_path(path):
                return path
        
        return None
    
    def _is_valid_path(self, path: str) -> bool:
        """
        Check if path points to a valid executable.
        
        Args:
            path: Path to check
            
        Returns:
            True if path exists and is executable
        """
        path_obj = Path(path)
        return path_obj.exists() and path_obj.is_file() and os.access(path, os.X_OK)
    
    def validate(self) -> bool:
        """
        Validate that the configured engine path is valid.
        
        Returns:
            True if engine path is valid and executable
        """
        if not self.engine_path:
            return False
        return self._is_valid_path(self.engine_path)
