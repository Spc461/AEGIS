"""Tests for Elo to engine settings mapping."""

import pytest
from stockfish_integration.elo_mapping import elo_to_engine_settings


class TestEloMapping:
    """Test Elo to engine settings conversion."""
    
    def test_minimum_elo(self):
        """Test minimum Elo (1200)."""
        settings = elo_to_engine_settings(1200)
        assert "depth" in settings
        assert "skill_level" in settings
        assert settings["depth"] >= 1
        assert 0 <= settings["skill_level"] <= 20
    
    def test_maximum_elo(self):
        """Test maximum Elo (3000)."""
        settings = elo_to_engine_settings(3000)
        assert "depth" in settings
        assert "skill_level" in settings
        assert settings["skill_level"] == 20
        assert settings["depth"] >= 15
    
    def test_medium_elo(self):
        """Test medium Elo ratings."""
        settings_1500 = elo_to_engine_settings(1500)
        settings_2000 = elo_to_engine_settings(2000)
        settings_2500 = elo_to_engine_settings(2500)
        
        # Higher Elo should generally result in higher settings
        assert settings_2500["skill_level"] > settings_1500["skill_level"]
        assert settings_2000["skill_level"] > settings_1500["skill_level"]
    
    def test_elo_too_low(self):
        """Test Elo below minimum raises ValueError."""
        with pytest.raises(ValueError, match="between 1200 and 3000"):
            elo_to_engine_settings(1000)
    
    def test_elo_too_high(self):
        """Test Elo above maximum raises ValueError."""
        with pytest.raises(ValueError, match="between 1200 and 3000"):
            elo_to_engine_settings(3500)
    
    def test_elo_progression(self):
        """Test that settings progress smoothly across Elo range."""
        prev_skill = -1
        test_elos = [1200, 1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800, 3000]
        
        for elo in test_elos:
            settings = elo_to_engine_settings(elo)
            # Skill level should never decrease as Elo increases
            assert settings["skill_level"] >= prev_skill
            prev_skill = settings["skill_level"]
    
    def test_boundary_values(self):
        """Test Elo values at boundaries."""
        # Test exact boundary values
        elo_to_engine_settings(1200)  # Minimum
        elo_to_engine_settings(3000)  # Maximum
        elo_to_engine_settings(1199 + 1)  # Just above minimum
        elo_to_engine_settings(3001 - 1)  # Just below maximum
