"""
Elo to Stockfish engine settings mapping.

Maps Elo ratings (1200-3000) to appropriate depth and skill level settings.
"""

from typing import Dict


def elo_to_engine_settings(elo: int) -> Dict[str, int]:
    """
    Convert Elo rating to Stockfish engine depth and skill level.
    
    Args:
        elo: Elo rating between 1200 and 3000
        
    Returns:
        Dictionary with 'depth' and 'skill_level' keys
        
    Raises:
        ValueError: If elo is outside the valid range
    """
    if not 1200 <= elo <= 3000:
        raise ValueError(f"Elo must be between 1200 and 3000, got {elo}")
    
    # Stockfish skill level ranges from 0 to 20
    # We'll map 1200-3000 ELO to appropriate settings
    
    if elo <= 1350:
        # Beginner level
        skill_level = 0
        depth = 1
    elif elo <= 1500:
        skill_level = 1
        depth = 2
    elif elo <= 1650:
        skill_level = 3
        depth = 3
    elif elo <= 1800:
        skill_level = 5
        depth = 5
    elif elo <= 2000:
        skill_level = 8
        depth = 8
    elif elo <= 2200:
        skill_level = 11
        depth = 10
    elif elo <= 2400:
        skill_level = 14
        depth = 12
    elif elo <= 2600:
        skill_level = 17
        depth = 15
    elif elo <= 2800:
        skill_level = 19
        depth = 18
    else:
        # Master level (2800-3000)
        skill_level = 20
        depth = 20
    
    return {
        "depth": depth,
        "skill_level": skill_level,
    }
