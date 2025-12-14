"""Tests for Stockfish engine integration.

Note: These tests require a valid Stockfish installation.
Set STOCKFISH_PATH or have stockfish in PATH to run these tests.
"""

import os
import pytest
from stockfish_integration import StockfishEngine, EngineError, EngineNotFoundError


# Skip all tests if Stockfish is not available
pytestmark = pytest.mark.skipif(
    not os.environ.get("STOCKFISH_PATH") and not os.path.exists("/usr/bin/stockfish"),
    reason="Stockfish not found. Set STOCKFISH_PATH to run these tests."
)


class TestStockfishEngine:
    """Test Stockfish engine integration."""
    
    @pytest.mark.asyncio
    async def test_engine_initialization(self):
        """Test engine can be initialized."""
        async with StockfishEngine() as engine:
            assert engine._engine is not None
    
    @pytest.mark.asyncio
    async def test_analyze_starting_position(self):
        """Test analyzing the starting chess position."""
        starting_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            result = await engine.analyze(starting_fen, elo=2000, time_limit=0.5)
            
            assert result.best_move_uci is not None
            assert result.best_move_san is not None
            assert result.evaluation is not None
            assert result.principal_variation is not None
            assert len(result.pv_moves) > 0
    
    @pytest.mark.asyncio
    async def test_analyze_with_different_elos(self):
        """Test analyzing with different Elo ratings."""
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            # Test various Elo levels
            for elo in [1200, 1800, 2400, 3000]:
                result = await engine.analyze(fen, elo=elo, time_limit=0.3)
                assert result.best_move_uci is not None
    
    @pytest.mark.asyncio
    async def test_analyze_without_elo(self):
        """Test analyzing at maximum strength (no Elo limit)."""
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            result = await engine.analyze(fen, elo=None, time_limit=0.5)
            assert result.best_move_uci is not None
    
    @pytest.mark.asyncio
    async def test_analyze_checkmate_position(self):
        """Test analyzing a checkmate position."""
        # Scholar's mate - should detect mate
        mate_fen = "r1bqkb1r/pppp1Qpp/2n2n2/4p3/2B1P3/8/PPPP1PPP/RNB1K1NR b KQkq - 0 4"
        
        async with StockfishEngine() as engine:
            result = await engine.analyze(mate_fen, elo=2000, time_limit=0.5)
            assert result.best_move_uci is not None
    
    @pytest.mark.asyncio
    async def test_invalid_fen(self):
        """Test that invalid FEN raises ValueError."""
        invalid_fen = "this is not a valid fen"
        
        async with StockfishEngine() as engine:
            with pytest.raises(ValueError, match="Invalid FEN"):
                await engine.analyze(invalid_fen, elo=2000)
    
    @pytest.mark.asyncio
    async def test_invalid_elo(self):
        """Test that invalid Elo raises ValueError."""
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            with pytest.raises(ValueError):
                await engine.analyze(fen, elo=500)  # Too low
            
            with pytest.raises(ValueError):
                await engine.analyze(fen, elo=5000)  # Too high
    
    @pytest.mark.asyncio
    async def test_analyze_multiple_positions(self):
        """Test analyzing multiple positions."""
        positions = [
            "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
            "rnbqkbnr/pp1ppppp/8/2p5/4P3/8/PPPP1PPP/RNBQKBNR w KQkq c6 0 2",
        ]
        
        async with StockfishEngine() as engine:
            results = await engine.analyze_multiple(positions, elo=2000, time_limit=0.3)
            assert len(results) == 2
            for result in results:
                assert result.best_move_uci is not None
    
    @pytest.mark.asyncio
    async def test_context_manager(self):
        """Test that engine can be used with async context manager."""
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            result = await engine.analyze(fen, elo=2000, time_limit=0.3)
            assert result is not None
        
        # Engine should be closed after context
        assert engine._engine is None
    
    @pytest.mark.asyncio
    async def test_manual_start_close(self):
        """Test manual start and close of engine."""
        engine = StockfishEngine()
        
        await engine.start()
        assert engine._engine is not None
        
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        result = await engine.analyze(fen, elo=2000, time_limit=0.3)
        assert result is not None
        
        await engine.close()
        assert engine._engine is None


class TestEngineErrors:
    """Test engine error handling."""
    
    def test_invalid_engine_path_raises_error(self):
        """Test that invalid engine path raises EngineNotFoundError."""
        with pytest.raises(EngineNotFoundError):
            StockfishEngine("/nonexistent/path/to/stockfish")
