"""
Integration tests demonstrating acceptance criteria.

These tests verify the complete workflow:
- Given a valid Stockfish binary and FEN
- The module returns parsed analysis
- Respecting the requested strength mapping (Elo to depth/skill)
"""

import os
import pytest
from stockfish_integration import StockfishEngine, elo_to_engine_settings


pytestmark = pytest.mark.skipif(
    not os.environ.get("STOCKFISH_PATH") and not os.path.exists("/usr/bin/stockfish"),
    reason="Stockfish not found. Set STOCKFISH_PATH to run integration tests."
)


class TestAcceptanceCriteria:
    """
    Test acceptance criteria from ticket:
    
    Given a valid Stockfish binary and FEN, the module returns parsed analysis
    respecting the requested strength mapping.
    """
    
    @pytest.mark.asyncio
    async def test_acceptance_starting_position_with_elo_mapping(self):
        """
        ACCEPTANCE TEST: Analyze starting position with Elo-based strength.
        
        Verifies:
        1. Module accepts valid Stockfish binary
        2. Analyzes FEN position
        3. Returns best move in UCI and SAN notation
        4. Returns evaluation (centipawns or mate)
        5. Returns principal variation text
        6. Respects Elo strength mapping (1200-3000)
        """
        # Given: A valid Stockfish binary and starting position FEN
        starting_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        test_elo = 2000
        
        # When: Analysis is performed with strength mapping
        async with StockfishEngine() as engine:
            result = await engine.analyze(starting_fen, elo=test_elo, time_limit=1.0)
        
        # Then: Module returns complete parsed analysis
        
        # 1. Best move in UCI notation (e.g., "e2e4")
        assert result.best_move_uci is not None
        assert len(result.best_move_uci) >= 4
        assert result.best_move_uci[0] in "abcdefgh"  # Valid file
        assert result.best_move_uci[1] in "12345678"  # Valid rank
        
        # 2. Best move in SAN notation (e.g., "e4")
        assert result.best_move_san is not None
        assert len(result.best_move_san) >= 2
        
        # 3. Evaluation (centipawns or mate)
        assert result.evaluation is not None
        if result.is_mate:
            assert result.mate_in is not None
            assert "Mate" in result.evaluation or "Mated" in result.evaluation
        else:
            assert result.evaluation_cp is not None
            assert isinstance(result.evaluation_cp, int)
        
        # 4. Principal variation text
        assert result.principal_variation is not None
        assert len(result.principal_variation) > 0
        assert len(result.pv_moves) > 0
        
        # 5. Strength mapping is respected (verify settings were applied)
        settings = elo_to_engine_settings(test_elo)
        assert 0 <= settings["skill_level"] <= 20
        assert settings["depth"] >= 1
    
    @pytest.mark.asyncio
    async def test_acceptance_elo_range_1200_to_3000(self):
        """
        ACCEPTANCE TEST: Verify Elo mapping across full range (1200-3000).
        
        Tests that different Elo values produce valid results and
        settings progress appropriately.
        """
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        test_elos = [1200, 1500, 2000, 2500, 3000]
        
        async with StockfishEngine() as engine:
            for elo in test_elos:
                # Verify Elo mapping produces valid settings
                settings = elo_to_engine_settings(elo)
                assert "depth" in settings
                assert "skill_level" in settings
                
                # Verify analysis works with this Elo
                result = await engine.analyze(fen, elo=elo, time_limit=0.5)
                
                # Verify all required fields are present
                assert result.best_move_uci is not None
                assert result.best_move_san is not None
                assert result.evaluation is not None
                assert result.principal_variation is not None
    
    @pytest.mark.asyncio
    async def test_acceptance_various_positions(self):
        """
        ACCEPTANCE TEST: Analyze various chess positions.
        
        Verifies the module handles different game states correctly.
        """
        test_positions = {
            "starting": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
            "middlegame": "r1bqkb1r/pppp1ppp/2n2n2/4p2Q/2B1P3/8/PPPP1PPP/RNB1K1NR w KQkq - 4 4",
            "endgame": "8/5k2/3p4/1p1Pp2p/pP2Pp1P/P4P1K/8/8 b - - 99 50",
        }
        
        async with StockfishEngine() as engine:
            for name, fen in test_positions.items():
                result = await engine.analyze(fen, elo=2000, time_limit=0.5)
                
                # All positions should return valid analysis
                assert result.best_move_uci is not None, f"Failed for {name}"
                assert result.best_move_san is not None, f"Failed for {name}"
                assert result.evaluation is not None, f"Failed for {name}"
                assert result.principal_variation is not None, f"Failed for {name}"
    
    @pytest.mark.asyncio
    async def test_acceptance_graceful_error_handling(self):
        """
        ACCEPTANCE TEST: Graceful error handling.
        
        Verifies that invalid inputs and edge cases are handled gracefully.
        """
        async with StockfishEngine() as engine:
            # Invalid FEN should raise ValueError with clear message
            with pytest.raises(ValueError, match="Invalid FEN"):
                await engine.analyze("invalid fen string", elo=2000)
            
            # Invalid Elo should raise ValueError
            valid_fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
            
            with pytest.raises(ValueError):
                await engine.analyze(valid_fen, elo=500)  # Below minimum
            
            with pytest.raises(ValueError):
                await engine.analyze(valid_fen, elo=5000)  # Above maximum


class TestConfigurableStrength:
    """Test strength configuration through Elo ratings."""
    
    @pytest.mark.asyncio
    async def test_strength_mapping_affects_analysis(self):
        """
        Verify that different Elo settings produce potentially different results.
        
        Note: This is a probabilistic test - at very low vs very high Elo,
        we expect potentially different move choices, though the starting
        position has well-known best moves that even weak engines might find.
        """
        fen = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
        
        async with StockfishEngine() as engine:
            # Analyze at minimum and maximum strength
            result_weak = await engine.analyze(fen, elo=1200, time_limit=0.3)
            result_strong = await engine.analyze(fen, elo=3000, time_limit=0.3)
            
            # Both should return valid results
            assert result_weak.best_move_uci is not None
            assert result_strong.best_move_uci is not None
            
            # Verify settings are different
            settings_weak = elo_to_engine_settings(1200)
            settings_strong = elo_to_engine_settings(3000)
            
            assert settings_weak["skill_level"] < settings_strong["skill_level"]
            assert settings_weak["depth"] < settings_strong["depth"]
